import cadquery as cq

inner_radius = 20.0
wall_thickness = 5.0
outer_radius = inner_radius + wall_thickness
thin_reduction = 2.0
thin_region_angle = 30.0
chamfer_size = 1.0
hole_diameter = 5.0
rib_height = 4.0
rib_thickness = 1.0

# Base elbow solid (quarter torus cross‑section)
base_profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, wall_thickness)
    .lineTo(inner_radius, wall_thickness)
    .close()
)
elbow_full = base_profile.revolve(90)

# Thinned wall sector cut (reduces outer radius locally)
thin_profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius + thin_reduction, 0)
    .lineTo(outer_radius - thin_reduction, 0)
    .lineTo(outer_radius - thin_reduction, wall_thickness)
    .lineTo(inner_radius + thin_reduction, wall_thickness)
    .close()
)
thin_cut = thin_profile.revolve(thin_region_angle).rotate((0, 0, 0), (0, 0, 1), 30)

elbow_thinned = elbow_full.cut(thin_cut)

# Internal reinforcing rib (adds material inside the elbow)
rib_profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, wall_thickness / 2 - rib_thickness / 2)
    .lineTo(inner_radius + rib_height, wall_thickness / 2 - rib_thickness / 2)
    .lineTo(inner_radius + rib_height, wall_thickness / 2 + rib_thickness / 2)
    .lineTo(inner_radius, wall_thickness / 2 + rib_thickness / 2)
    .close()
)
rib = rib_profile.revolve(90)

elbow_with_rib = elbow_thinned.union(rib)

# Chamfer outer radius edge for safety
outer_edges = elbow_with_rib.edges().filter(
    lambda e: e.geomType() == "CIRCLE" and abs(e.radius() - outer_radius) < 1e-3
)
elbow_chamfered = outer_edges.chamfer(chamfer_size)

# Drilling clearance holes at pipe terminations
hole_cyl_start = cq.Solid.makeCylinder(
    hole_diameter / 2,
    wall_thickness * 2,
    (inner_radius + wall_thickness / 2, 0, 0),
    (1, 0, 0),
)
hole_cyl_end = cq.Solid.makeCylinder(
    hole_diameter / 2,
    wall_thickness * 2,
    (0, inner_radius + wall_thickness / 2, 0),
    (0, 1, 0),
)
result = elbow_chamfered.cut(hole_cyl_start).cut(hole_cyl_end)

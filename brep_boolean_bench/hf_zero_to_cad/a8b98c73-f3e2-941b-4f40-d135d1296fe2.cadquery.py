import cadquery as cq

# Parameters
panel_width = 80.0
panel_height = 100.0
panel_thickness = 8.0
corner_radius = 5.0
bevel_size = 1.0
blind_hole_diameter = 4.0
blind_hole_depth = 5.0
blind_hole_spacing = 10.0
blind_hole_count = 6
connector_hole_diameter = 6.0
connector_hole_spacing = 12.0
connector_hole_count = 4
pocket_width = 30.0
pocket_height = 20.0
pocket_depth = panel_thickness
rib_width = 10.0
rib_height = 30.0
rib_thickness = 2.0

# Base panel sketch with rounded corners
half_w = panel_width / 2.0
half_h = panel_height / 2.0
r = corner_radius

panel_profile = (
    cq.Workplane("XY")
    .moveTo(-half_w + r, -half_h)
    .lineTo(half_w - r, -half_h)
    .threePointArc((half_w, -half_h), (half_w, -half_h + r))
    .lineTo(half_w, half_h - r)
    .threePointArc((half_w, half_h), (half_w - r, half_h))
    .lineTo(-half_w + r, half_h)
    .threePointArc((-half_w, half_h), (-half_w, half_h - r))
    .lineTo(-half_w, -half_h + r)
    .threePointArc((-half_w, -half_h), (-half_w + r, -half_h))
    .close()
)

# Extrude the panel
result = panel_profile.extrude(panel_thickness)

# Central rectangular pocket (through thickness)
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .rect(pocket_width, pocket_height)
    .cutBlind(pocket_depth)
)

# Rib on back side for stiffness
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

# Linear row of blind fastener holes on front face
result = (
    result.faces(">Z")
    .workplane()
    .center(-((blind_hole_count - 1) * blind_hole_spacing) / 2.0, 0)
    .rarray(blind_hole_spacing, 0, blind_hole_count, 1)
    .hole(blind_hole_diameter, blind_hole_depth)
)

# Linear row of connector clearance holes (through)
result = (
    result.faces(">Z")
    .workplane()
    .center(0, -panel_height / 4.0)
    .rarray(connector_hole_spacing, 0, connector_hole_count, 1)
    .hole(connector_hole_diameter)
)

# Bevel (chamfer) on all top edges for safety
result = result.edges(">Z").chamfer(bevel_size)

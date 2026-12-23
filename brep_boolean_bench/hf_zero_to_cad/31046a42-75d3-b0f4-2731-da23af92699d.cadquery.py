import cadquery as cq

# Parameters
outer_radius = 30.0
inner_radius = 20.0
clamp_length = 60.0
rib_height = 8.0
rib_thickness = 4.0
rib_offset = 12.0
counterbore_diameter = 12.0
counterbore_depth = 10.0
mounting_hole_diameter = 6.0
chamfer_size = 0.8

# Derived geometry
rib_base_y = clamp_length - rib_offset - rib_height

# Build the revolved clamp body with internal rib
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, clamp_length)
    .lineTo(inner_radius, clamp_length)
    .lineTo(inner_radius, rib_base_y + rib_height)
    .lineTo(inner_radius + rib_thickness, rib_base_y + rib_height)
    .lineTo(inner_radius + rib_thickness, rib_base_y)
    .lineTo(inner_radius, rib_base_y)
    .lineTo(inner_radius, 0)
    .close()
)

body = profile.revolve()

# Create through hole (shaft) and counterbore
shaft_hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(mounting_hole_diameter / 2)
    .extrude(clamp_length)
)

counterbore = (
    cq.Workplane("XY")
    .center(0, clamp_length - counterbore_depth / 2)
    .circle(counterbore_diameter / 2)
    .extrude(counterbore_depth)
)

cut_tool = shaft_hole.union(counterbore)

result = body.cut(cut_tool)

# Chamfer vertical edges for safety
result = result.edges("|Z").chamfer(chamfer_size)

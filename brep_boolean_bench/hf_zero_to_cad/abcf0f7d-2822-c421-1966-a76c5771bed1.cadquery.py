import cadquery as cq

outer_diameter = 80.0
wall_thickness = 5.0
cap_height = 30.0
split_width = 3.0
split_depth = 2.0
split_height_factor = 0.8
groove_radius = 30.0
groove_width = 6.0
groove_depth = 2.0
groove_height = 15.0
tap_diameter = 6.0
tap_depth = 20.0
chamfer_size = 0.8

outer_radius = outer_diameter / 2.0
inner_radius = outer_radius - wall_thickness

base = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, cap_height - wall_thickness)
    .lineTo(inner_radius, cap_height - wall_thickness)
    .lineTo(inner_radius, 0)
    .close()
    .revolve()
)

split_cut = (
    cq.Workplane("XY")
    .box(split_width, split_depth, cap_height * split_height_factor)
    .translate((outer_radius - split_depth / 2.0, 0, cap_height * (1 - split_height_factor) / 2.0))
)

groove_cyl = (
    cq.Workplane("XY")
    .workplane(offset=groove_height)
    .circle(groove_radius)
    .extrude(-groove_depth)
)

result = base.cut(split_cut).cut(groove_cyl)

result = result.faces(">Z").workplane().hole(tap_diameter, tap_depth)

result = result.edges("|Z").chamfer(chamfer_size)

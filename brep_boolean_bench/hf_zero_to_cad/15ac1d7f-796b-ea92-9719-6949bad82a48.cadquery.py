import cadquery as cq

outer_length = 80.0
outer_width = 50.0
outer_height = 20.0
wall_thickness = 1.5
rib_thickness = 2.0
rib_width = 4.0
rib_height = 8.0
rib_spacing_x = 10.0
rib_spacing_y = 12.0
rib_count_x = 5
rib_count_y = 3
opening_length = 30.0
opening_width = 20.0
opening_fillet_radius = 0.5

case = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, outer_height, centered=(True, True, False))
    .faces()
    .shell(-wall_thickness)
)

opening = (
    cq.Workplane("XY")
    .rect(opening_length, opening_width)
    .extrude(-wall_thickness - 0.1)
)

case = case.cut(opening).edges("|Z").fillet(opening_fillet_radius)

rib_profile = (
    case
    .faces("<Z")
    .workplane()
    .rect(rib_thickness, rib_width)
    .rarray(rib_spacing_x, rib_spacing_y, rib_count_x, rib_count_y)
    .extrude(rib_height)
)

case = case.union(rib_profile)

result = case
import cadquery as cq

rail_length = 80.0
outer_width = 20.0
outer_height = 10.0
wall_thickness = 2.0
rib_height = 3.0
rib_width = 2.0
rib_offset = 2.5
rib_end_setback = 4.0
hole_diameter = 5.0
hole_spacing_x = 6.0
hole_spacing_y = 4.0
hole_rows = 2
hole_cols = 2

result = (
    cq.Workplane("XY")
    .rect(outer_width, outer_height)
    .extrude(rail_length)
    .faces(">Z")
    .shell(-wall_thickness)
)

for normal in [">Z", "<Z"]:
    result = (
        result.faces(normal)
        .workplane()
        .rarray(hole_spacing_x, hole_spacing_y, hole_cols, hole_rows)
        .hole(hole_diameter)
    )

rib_length = rail_length - 2 * rib_end_setback
for sign in (1, -1):
    x_center = sign * (outer_width / 2 - rib_width / 2)
    for y_offset in (rib_offset, -rib_offset):
        rib = (
            cq.Workplane("YZ")
            .rect(rib_height, rib_length)
            .extrude(rib_width)
            .translate((x_center, y_offset, rib_end_setback))
        )
        result = result.union(rib)

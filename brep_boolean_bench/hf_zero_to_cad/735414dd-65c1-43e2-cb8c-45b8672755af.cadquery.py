import cadquery as cq

outer_width = 80.0
outer_height = 40.0
wall_thickness = 1.0
flange_length = 15.0
channel_depth = 20.0
corner_relief = 2.0
hole_diameter = 3.0
hole_depth = 5.0
hole_offset_frac = 0.25

half_flange = flange_length / 2.0
hole_y_offset = outer_height * hole_offset_frac

result = (
    cq.Workplane("XY")
    .moveTo(-flange_length, 0)
    .lineTo(outer_width + flange_length, 0)
    .lineTo(outer_width + flange_length, outer_height)
    .lineTo(-flange_length, outer_height)
    .close()
    .extrude(channel_depth)
    .edges("|Z")
    .chamfer(corner_relief)
    .faces(">Z")
    .shell(-wall_thickness)
    .faces(">Z")
    .workplane()
    .pushPoints([
        (-half_flange, hole_y_offset),
        (-half_flange, outer_height - hole_y_offset),
        (outer_width + half_flange, hole_y_offset),
        (outer_width + half_flange, outer_height - hole_y_offset)
    ])
    .hole(hole_diameter, hole_depth)
)

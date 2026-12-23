import cadquery as cq

total_length = 80
arm_width = 20
arm_thickness = 8
tip_length = 20
tip_width = 5
body_length = total_length - tip_length
hole_diameter = 4
hole_spacing = 8
num_holes = 4
hole_start = 20
hole_depth = arm_thickness - 2
chamfer_distance = 1
rib_length = 30
rib_width = 3
rib_height = 2
rib_offset_x = 10

base = (
    cq.Workplane("XY")
    .polyline([
        (0, -arm_width/2),
        (body_length, -arm_width/2),
        (total_length, -tip_width/2),
        (total_length, tip_width/2),
        (body_length, arm_width/2),
        (0, arm_width/2),
    ])
    .close()
    .extrude(arm_thickness)
)

result = (
    base
    .faces("<Z")
    .workplane()
    .center(rib_offset_x, 0)
    .rect(rib_length, rib_width)
    .extrude(rib_height)
    .faces(">Z")
    .workplane()
    .center(hole_start, 0)
    .rarray(hole_spacing, 0, num_holes, 1)
    .circle(hole_diameter/2)
    .cutBlind(-hole_depth)
    .faces(">X")
    .edges()
    .chamfer(chamfer_distance)
)

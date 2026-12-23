import cadquery as cq

bracket_length = 80
bracket_width = 30
bracket_thickness = 5
flange_width = 25
flange_height = 20
slot_length = 30
slot_width = 5
slot_offset = 10
mount_hole_diameter = 6
chamfer = 0.5

points = [
    (0, 0),
    (bracket_length, 0),
    (bracket_length, bracket_width),
    (bracket_length - flange_width, bracket_width),
    (bracket_length - flange_width, bracket_width + flange_height),
    (0, bracket_width + flange_height),
    (0, 0)
]

profile = cq.Workplane("XY").polyline(points).close()

base = profile.extrude(bracket_thickness)

slot_center_x = bracket_length - flange_width/2
slot_center_y = bracket_width + slot_offset + slot_width/2
slot = (
    cq.Workplane("XY")
    .center(slot_center_x, slot_center_y)
    .rect(slot_length, slot_width)
    .extrude(bracket_thickness + 2)
)

bracket = base.cut(slot)

hole_y = bracket_width/2
hole1_x = bracket_length/4
hole2_x = 3*bracket_length/4
hole_positions = [(hole1_x, hole_y), (hole2_x, hole_y)]

bracket = (
    bracket
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_diameter)
)

result = bracket.edges().chamfer(chamfer)

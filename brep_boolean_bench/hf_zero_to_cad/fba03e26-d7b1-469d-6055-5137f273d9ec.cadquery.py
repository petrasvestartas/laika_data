import cadquery as cq

base_length = 80.0
base_width = 60.0
base_thickness = 5.0
frame_outer_length = 70.0
frame_outer_width = 50.0
frame_inner_length = 60.0
frame_inner_width = 40.0
frame_height = 8.0
slot_width = 4.0
slot_length = 30.0
screw_hole_dia = 4.0
counterbore_dia = 8.0
counterbore_depth = 3.0
screw_hole_depth = base_thickness + 2.0
hole_offset_x = (base_length/2) - 10.0
hole_offset_y = (base_width/2) - 10.0
chamfer_size = 0.5

assembly = cq.Workplane('XY').box(base_length, base_width, base_thickness, centered=(True, True, False))
assembly = (assembly
    .faces('>Z')
    .workplane()
    .rect(frame_outer_length, frame_outer_width)
    .extrude(frame_height)
)
assembly = (assembly
    .faces('>Z')
    .workplane()
    .rect(frame_inner_length, frame_inner_width)
    .cutBlind(-frame_height)
)
# slot +Y
assembly = (assembly
    .faces('>Z')
    .workplane()
    .center(0, frame_outer_width/2 - slot_width/2)
    .rect(slot_width, slot_length)
    .cutBlind(-frame_height)
)
# slot -Y
assembly = (assembly
    .faces('>Z')
    .workplane()
    .center(0, -(frame_outer_width/2 - slot_width/2))
    .rect(slot_width, slot_length)
    .cutBlind(-frame_height)
)
assembly = (assembly
    .faces('<Z')
    .workplane()
    .pushPoints([
        (hole_offset_x, hole_offset_y),
        (-hole_offset_x, hole_offset_y),
        (hole_offset_x, -hole_offset_y),
        (-hole_offset_x, -hole_offset_y)
    ])
    .cskHole(screw_hole_dia, counterbore_dia, screw_hole_depth, counterbore_depth)
)
assembly = assembly.edges('|Z').chamfer(chamfer_size)
result = assembly
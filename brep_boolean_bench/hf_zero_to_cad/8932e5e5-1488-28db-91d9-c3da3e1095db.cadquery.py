import cadquery as cq

arm_length = 40
arm_width = 20
thickness = 8
hole_dia = 15
fillet_radius = 2
chamfer_size = 1.5
ts_head_w = 12
ts_head_h = 6
ts_stem_w = 4
ts_stem_l = 20
ts_depth = thickness
slot_offset = 10

cross_sketch = (
    cq.Sketch()
    .rect(arm_width, 2 * arm_length)
    .rect(2 * arm_length, arm_width)
)

result = (
    cq.Workplane("XY")
    .placeSketch(cross_sketch)
    .extrude(thickness)
    .faces(">Z")
    .workplane()
    .hole(hole_dia)
    .edges("|Z")
    .chamfer(chamfer_size)
    .edges("|Z")
    .fillet(fillet_radius)
)

def add_tslot(part, x, y, rotation_deg):
    part = (
        part
        .faces(">Z")
        .workplane()
        .center(x, y)
        .transformed(offset=(0, 0, 0), rotate=(0, 0, rotation_deg))
        .rect(ts_head_w, ts_head_h)
        .cutBlind(-ts_depth)
    )
    part = (
        part
        .faces(">Z")
        .workplane()
        .center(x, y)
        .transformed(offset=(0, 0, 0), rotate=(0, 0, rotation_deg))
        .center(0, -(ts_head_h / 2 + ts_stem_l / 2))
        .rect(ts_stem_w, ts_stem_l)
        .cutBlind(-ts_depth)
    )
    return part

slot_positions = [
    (0, arm_length - slot_offset, 0),
    (0, - (arm_length - slot_offset), 0),
    (arm_length - slot_offset, 0, 90),
    (- (arm_length - slot_offset), 0, 90),
]

for pos in slot_positions:
    result = add_tslot(result, *pos)

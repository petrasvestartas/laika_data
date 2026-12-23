import cadquery as cq

knob_body_radius = 30.0
knob_body_height = 12.0
knob_dome_height = 8.0
pilot_hole_diameter = 4.0
chamfer_size = 0.8
slot_width = 4.0
slot_length = 12.0
slot_offset = 20.0

base = (
    cq.Workplane('XY')
    .circle(knob_body_radius)
    .extrude(knob_body_height)
    .faces('>Z')
    .workplane()
    .pushPoints([(-slot_offset, 0), (slot_offset, 0)])
    .rect(slot_length, slot_width)
    .cutBlind(-knob_body_height)
)

sphere = (
    cq.Workplane('XY')
    .sphere(knob_dome_height)
    .translate((0, 0, knob_body_height))
)

union_body = base.union(sphere)

result = (
    union_body
    .faces('>Z')
    .workplane()
    .hole(pilot_hole_diameter)
    .faces('>Z')
    .edges()
    .chamfer(chamfer_size)
)

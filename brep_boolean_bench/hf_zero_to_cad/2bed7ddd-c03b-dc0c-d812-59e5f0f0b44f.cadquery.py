import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    bar_length=80.0,
    bar_height=20.0,
    bar_thickness=10.0,
    notch_start=-10.0,
    notch_end=10.0,
    notch_height=10.0,
    slot_width=4.0,
    slot_length=12.0,
    slot_spacing=15.0,
    num_slots=3,
    chamfer_dist=2.0,
    hole_offset=30.0,
    hole_diameter=5.0,
    cbore_diameter=8.0,
    cbore_depth=4.0
)

profile = (
    cq.Workplane("XY")
    .moveTo(-m.bar_length/2, -m.bar_height/2)
    .lineTo(-m.bar_length/2, m.bar_height/2)
    .lineTo(m.notch_start, m.bar_height/2)
    .lineTo(m.notch_start, m.notch_height/2)
    .lineTo(m.notch_end, m.notch_height/2)
    .lineTo(m.notch_end, m.bar_height/2)
    .lineTo(m.bar_length/2, m.bar_height/2)
    .lineTo(m.bar_length/2, -m.bar_height/2)
    .close()
)

base = profile.extrude(m.bar_thickness)

result = base
for i in range(m.num_slots):
    x = -m.bar_length/2 + m.slot_spacing + i * m.slot_spacing
    result = (
        result.faces(">Z").workplane()
        .pushPoints([(x, 0)])
        .rect(m.slot_length, m.slot_width)
        .cutBlind(-m.bar_thickness/2)
    )

# chamfer the end face (+X direction)
result = result.faces(">X").edges().chamfer(m.chamfer_dist)

# add cbore holes for lid fixation
result = (
    result.faces(">Z").workplane()
    .pushPoints([(-m.hole_offset, 0), (m.hole_offset, 0)])
    .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
)

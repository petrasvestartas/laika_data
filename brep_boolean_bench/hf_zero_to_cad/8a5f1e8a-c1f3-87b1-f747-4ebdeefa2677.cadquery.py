import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    width=40.0,
    length=60.0,
    thickness=10.0,
    slot_width=6.0,
    slot_length=50.0,
    hole_diameter=4.0,
    hole_spacing=20.0,
    chamfer=1.0,
)

hole_positions = [
    (0, 0),
    (m.hole_spacing/2, 0),
    (-m.hole_spacing/2, 0),
]

result = (
    cq.Workplane('XY')
    .rect(m.width, m.length)
    .extrude(m.thickness)
    .faces('>Z').workplane()
    .center(0, 0)
    .rect(m.slot_width, m.slot_length)
    .cutBlind(-m.thickness)
    .faces('>Z').workplane()
    .pushPoints(hole_positions)
    .hole(m.hole_diameter)
    .faces('>Z').edges()
    .chamfer(m.chamfer)
)

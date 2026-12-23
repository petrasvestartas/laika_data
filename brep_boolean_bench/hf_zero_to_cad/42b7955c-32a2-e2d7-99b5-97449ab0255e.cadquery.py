import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    base_width=70.0,
    base_height=20.0,
    top_width=30.0,
    top_height=15.0,
    loft_height=25.0,
    slot_width=12.0,
    slot_height=6.0,
    fillet_radius=1.5,
    hole=Measures(
        offset=20.0,
        diameter=3.0
    )
)

bottom_sketch = (
    cq.Sketch()
    .rect(m.base_width, m.base_height)
    .slot(m.slot_width, m.slot_height, mode='s')
)

top_sketch = (
    cq.Sketch()
    .rect(m.top_width, m.top_height)
    .slot(m.slot_width * 0.6, m.slot_height * 0.6, mode='s')
)

top_sketch_moved = top_sketch.moved(cq.Vector(0, 0, m.loft_height))

result = (
    cq.Workplane('XY')
    .placeSketch(bottom_sketch, top_sketch_moved)
    .loft()
    .faces('>Z').edges().fillet(m.fillet_radius)
    .faces('>Z').workplane()
    .pushPoints([(m.hole.offset, 0)])
    .hole(m.hole.diameter)
)

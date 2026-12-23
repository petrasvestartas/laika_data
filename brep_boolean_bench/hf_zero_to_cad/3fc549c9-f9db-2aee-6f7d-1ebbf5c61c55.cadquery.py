import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    thickness=12.0,
    height=25.0,
    step_back=5.0,
    step_down=5.0,
    fillet_radius=2.0,
    hole=Measures(
        diameter=4.0,
        depth=15.0,
        offset=6.0
    )
)

profile = (
    cq.Workplane('XZ')
    .polyline([
        (0, 0),
        (m.thickness, 0),
        (m.thickness, m.height),
        (m.thickness - m.step_back, m.height),
        (m.thickness - m.step_back, m.height - m.step_down),
        (0, m.height - m.step_down)
    ])
    .close()
)

result = (
    profile
    .revolve(360)
    .faces('>Z')
    .edges()
    .fillet(m.fillet_radius)
    .faces('>Z')
    .workplane()
    .center(m.hole.offset, 0)
    .hole(m.hole.diameter, m.hole.depth)
)

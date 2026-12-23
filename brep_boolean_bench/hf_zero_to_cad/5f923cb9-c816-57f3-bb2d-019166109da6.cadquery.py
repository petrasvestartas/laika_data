import cadquery as cq
from types import SimpleNamespace as Measures

class WallBracket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        base = (
            cq.Workplane('XY')
            .sketch()
            .rect(m.base_width, m.base_height)
            .rect(m.base_width - 10, m.base_height - 20, mode='s')
            .finalize()
            .extrude(m.base_thickness)
        )
        flange = (
            cq.Workplane('XY')
            .workplane(offset=m.base_thickness - m.interference)
            .rect(m.flange_width, m.flange_height)
            .extrude(m.flange_thickness + m.interference)
        )
        model = base.union(flange)
        hole_positions = [
            ( m.hole_spacing/2,  m.hole_spacing/2),
            (-m.hole_spacing/2,  m.hole_spacing/2),
            ( m.hole_spacing/2, -m.hole_spacing/2),
            (-m.hole_spacing/2, -m.hole_spacing/2),
        ]
        model = (
            model.faces('>Z')
            .workplane(offset=m.base_thickness + m.flange_thickness)
            .pushPoints(hole_positions)
            .cskHole(
                diameter=m.hole_dia,
                depth=m.flange_thickness + 1,
                cskDiameter=m.head_dia,
                cskAngle=m.head_angle,
            )
        )
        rib_width = m.rib_width
        rib_depth = m.rib_depth
        rib_spacing = m.rib_spacing
        num_ribs = int(m.base_height // rib_spacing)
        y_positions = [(-m.base_height/2 + rib_spacing/2 + i * rib_spacing) for i in range(num_ribs)]
        model = (
            model.faces('<Z')
            .workplane()
            .pushPoints([(0, y) for y in y_positions])
            .rect(rib_width, rib_spacing*0.8)
            .cutBlind(rib_depth)
        )
        model = model.edges('>Z').chamfer(m.chamfer)
        self.model = model

measures = Measures(
    base_width=80.0,
    base_height=60.0,
    base_thickness=6.0,
    flange_width=50.0,
    flange_height=40.0,
    flange_thickness=8.0,
    interference=0.5,
    hole_dia=4.5,
    head_dia=9.0,
    head_angle=90,
    hole_spacing=30.0,
    chamfer=1.0,
    rib_width=6.0,
    rib_depth=3.0,
    rib_spacing=15.0,
)

result = WallBracket(cq.Workplane('XY'), measures).model
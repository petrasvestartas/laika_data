import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        vertical_leg = (
            cq.Workplane("XY")
            .box(m.leg_thickness, m.leg_thickness, m.vertical_leg_length)
            .translate((0, 0, m.vertical_leg_length / 2))
        )
        horizontal_leg = (
            cq.Workplane("XY")
            .box(m.horizontal_leg_length, m.leg_thickness, m.leg_thickness)
            .translate((m.horizontal_leg_length / 2, 0, m.vertical_leg_length + m.leg_thickness / 2))
        )
        horizontal_leg = (
            horizontal_leg.faces(">Z")
            .workplane()
            .center(m.horizontal_leg_length / 2 - m.pad_size / 2 - m.pad_offset, 0)
            .rect(m.pad_size, m.pad_size)
            .cutBlind(m.pad_depth)
        )
        base = vertical_leg.union(horizontal_leg)
        chamfered = (
            base.edges()
            .filter(
                lambda e: e.Length() > m.chamfer_size * 2 and abs(e.Center().x) > (m.leg_thickness / 2 + 0.1)
            )
            .chamfer(m.chamfer_size)
        )
        drilled = (
            chamfered.workplane(offset=m.vertical_leg_length)
            .center(0, 0)
            .rect(m.hole_spacing, m.hole_spacing, forConstruction=True)
            .vertices()
            .hole(m.hole_diameter)
        )
        self.model = drilled

measures = Measures(
    leg_thickness=6.0,
    vertical_leg_length=60.0,
    horizontal_leg_length=50.0,
    pad_size=14.0,
    pad_depth=4.0,
    pad_offset=5.0,
    chamfer_size=2.0,
    hole_diameter=4.0,
    hole_spacing=30.0,
)

result = LBracket(cq.Workplane("XY"), measures).model
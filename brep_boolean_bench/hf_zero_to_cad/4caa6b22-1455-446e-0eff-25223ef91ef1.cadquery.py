import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        leg1 = (
            self.model
            .workplane()
            .rect(m.leg_width, m.leg_thickness)
            .extrude(m.leg1_length)
        )
        leg2 = (
            self.model
            .workplane()
            .transformed(rotate=(0, 90, 0))
            .rect(m.leg_width, m.leg_thickness)
            .extrude(m.leg2_length)
        )
        base = leg1.union(leg2)
        gusset = (
            cq.Workplane()
            .rect(m.gusset_width, m.gusset_depth)
            .workplane(offset=m.gusset_offset1)
            .transformed(rotate=(0, 90, 0))
            .rect(m.gusset_width, m.gusset_depth)
            .loft()
        )
        combined = base.union(gusset)
        filleted = combined.fillet(m.fillet_radius)
        final = filleted.hole(m.hole_diameter)
        self.model = final

measures = Measures(
    leg_width=20.0,
    leg_thickness=8.0,
    leg1_length=70.0,
    leg2_length=70.0,
    gusset_width=10.0,
    gusset_depth=6.0,
    gusset_offset1=8.0,
    fillet_radius=2.0,
    hole_diameter=6.0,
)

result = LBracket(cq.Workplane("XY"), measures).model
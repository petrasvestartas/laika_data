import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .polyline([
                (0, 0),
                (m.short_leg, 0),
                (m.short_leg, m.thickness),
                (m.short_leg + m.thickness, m.thickness),
                (m.short_leg + m.thickness, m.long_leg + m.thickness),
                (0, m.long_leg + m.thickness),
                (0, 0),
            ])
            .close()
            .extrude(m.depth)
        )
        base = base.edges("|Z").fillet(m.fillet_radius)
        gusset = (
            cq.Workplane("XY")
            .polyline([
                (0, 0),
                (m.gusset_width, 0),
                (0, m.gusset_height),
            ])
            .close()
            .extrude(m.gusset_thickness)
            .translate((m.short_leg, m.thickness, 0))
        )
        model = base.union(gusset)
        hole_x_positions = [m.short_leg / 4, m.short_leg / 2, 3 * m.short_leg / 4]
        hole_pts = [(x, 0) for x in hole_x_positions]
        model = (
            model.faces(">Y")
            .workplane()
            .pushPoints(hole_pts)
            .hole(m.hole_diameter)
        )
        slot_center_y = m.long_leg / 2 + m.thickness / 2
        model = (
            model.faces("<X")
            .workplane()
            .center(m.short_leg + m.thickness / 2, slot_center_y)
            .rect(m.slot_width, m.slot_height)
            .cutBlind(-m.depth)
        )
        self.model = model

measures = Measures(
    short_leg=45.0,
    long_leg=80.0,
    thickness=8.0,
    depth=10.0,
    fillet_radius=2.0,
    gusset_width=12.0,
    gusset_height=12.0,
    gusset_thickness=3.0,
    hole_diameter=5.0,
    slot_width=20.0,
    slot_height=8.0,
)

result = LBracket(cq.Workplane("XY"), measures).model

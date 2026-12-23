import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        profile = (
            self.workplane
            .polyline([
                (0, 0),
                (0, m.leg_height),
                (m.leg_thickness, m.leg_height),
                (m.leg_thickness, m.flange_thickness),
                (m.flange_length, m.flange_thickness),
                (m.flange_length, 0),
                (0, 0)
            ])
            .close()
        )
        solid = profile.extrude(m.thickness)
        notch = (
            cq.Workplane("XY")
            .rect(m.notch_width, m.notch_height)
            .extrude(m.thickness)
            .translate((m.leg_thickness/2,
                        m.leg_height - m.notch_offset - m.notch_height/2,
                        0))
        )
        solid = solid.cut(notch)
        # Fillet inner corner edge only
        inner_edge = solid.edges().filter(
            lambda e: abs(e.Center().x - m.leg_thickness) < 0.01
            and abs(e.Center().y - m.flange_thickness) < 0.01
        )
        solid = inner_edge.fillet(m.fillet_radius)
        hole_positions = [
            (m.leg_thickness/2, m.leg_height/2),
            (m.leg_thickness/2, m.leg_height - m.hole_edge_margin),
            (m.flange_length - m.hole_edge_margin, m.flange_thickness/2)
        ]
        solid = (
            solid
            .faces(">Z")
            .workplane()
            .pushPoints(hole_positions)
            .hole(m.hole_diameter)
        )
        self.model = solid

measures = Measures(
    leg_height=70,
    flange_length=50,
    thickness=8,
    leg_thickness=8,
    flange_thickness=8,
    notch_width=6,
    notch_height=15,
    notch_offset=10,
    fillet_radius=3,
    hole_diameter=4,
    hole_edge_margin=5
)

result = LBracket(cq.Workplane("XY"), measures).model
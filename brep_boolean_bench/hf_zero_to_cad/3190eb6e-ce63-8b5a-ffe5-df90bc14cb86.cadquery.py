import cadquery as cq
from types import SimpleNamespace as Measures

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        profile = [
            (0, 0),
            (m.leg_thickness, 0),
            (m.leg_thickness, m.vertical_height - m.rib_height),
            (m.rib_width, m.vertical_height - m.rib_height),
            (m.rib_width, m.vertical_height),
            (m.horizontal_length, m.vertical_height),
            (m.horizontal_length, 0),
        ]
        self.model = (
            cq.Workplane("XY")
            .polyline(profile)
            .close()
            .extrude(m.bracket_thickness)
            .faces(">Z")
            .workplane()
            .move(m.hole_offset_x, m.hole_offset_y)
            .hole(m.hole_diameter)
            .faces(">X")
            .edges()
            .chamfer(m.chamfer_size)
        )

measures = Measures(
    leg_thickness=10.0,
    vertical_height=80.0,
    horizontal_length=70.0,
    rib_width=20.0,
    rib_height=15.0,
    bracket_thickness=12.0,
    chamfer_size=5.0,
    hole_diameter=7.0,
    hole_offset_x=35.0,
    hole_offset_y=4.0,
)

result = LBracket(cq.Workplane("XY"), measures).model

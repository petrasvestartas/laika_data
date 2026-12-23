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
                (m.horiz_length, 0),
                (m.horiz_length, m.thickness),
                (m.thickness, m.thickness),
                (m.thickness, m.vert_length + m.thickness),
                (0, m.vert_length + m.thickness),
                (0, 0)
            ])
            .close()
            .extrude(m.thickness)
        )
        chamfered = base.edges("|Z").chamfer(m.chamfer)
        pocketed = (
            chamfered.faces(">Z").workplane()
            .center(m.horiz_length/2, m.thickness/2)
            .rect(m.pocket_width, m.pocket_depth)
            .cutBlind(-m.thickness)
        )
        drilled = (
            pocketed.faces(">Z").workplane()
            .center(m.thickness/2, m.vert_length/4)
            .hole(m.mount_hole_dia)
            .workplane()
            .center(m.thickness/2, 3*m.vert_length/4)
            .hole(m.mount_hole_dia)
        )
        self.model = drilled

measures = Measures(
    horiz_length=80.0,
    vert_length=50.0,
    thickness=10.0,
    pocket_width=30.0,
    pocket_depth=6.0,
    mount_hole_dia=5.0,
    chamfer=4.0,
)

result = LBracket(cq.Workplane("XY"), measures).model

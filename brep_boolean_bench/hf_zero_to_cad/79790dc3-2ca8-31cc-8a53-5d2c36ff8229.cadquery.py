import cadquery as cq

class LBracket:
    def __init__(self, workplane, measures):
        self.model = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        pts = [
            (0, 0),
            (m.leg1, 0),
            (m.leg1, m.thickness_xy),
            (m.thickness_xy, m.thickness_xy),
            (m.thickness_xy, m.leg2),
            (0, m.leg2),
        ]
        profile = cq.Workplane("XY").polyline(pts).close()
        self.model = profile.extrude(m.bracket_thickness)
        # recessed pocket on horizontal leg
        self.model = (
            self.model
            .faces(">Z")
            .workplane()
            .center(m.leg1 - m.pocket_offset - m.pocket_length/2, m.thickness_xy/2)
            .rect(m.pocket_length, m.pocket_width)
            .cutBlind(-m.pocket_depth)
        )
        # clearance holes on horizontal leg (3)
        self.model = (
            self.model
            .faces(">Z")
            .workplane()
            .center(m.leg1/2, m.thickness_xy/2)
            .rarray(m.hole_spacing, 0, 3, 1, center=True)
            .vertices()
            .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
        )
        # clearance holes on vertical leg (3)
        self.model = (
            self.model
            .faces(">Z")
            .workplane()
            .center(m.thickness_xy/2, m.leg2/2)
            .rarray(0, m.hole_spacing, 1, 3, center=True)
            .vertices()
            .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
        )
        # chamfer outer edges
        self.model = self.model.edges("|Z").chamfer(m.chamfer)

class Measures:
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

measures = Measures(
    leg1=80.0,
    leg2=60.0,
    thickness_xy=20.0,
    bracket_thickness=8.0,
    pocket_length=30.0,
    pocket_width=15.0,
    pocket_offset=10.0,
    pocket_depth=4.0,
    hole_diameter=5.0,
    cbore_diameter=7.5,
    cbore_depth=2.0,
    hole_spacing=25.0,
    chamfer=1.0
)

result = LBracket(cq.Workplane("XY"), measures).model
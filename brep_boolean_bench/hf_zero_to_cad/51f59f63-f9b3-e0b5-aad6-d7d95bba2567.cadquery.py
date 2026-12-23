import cadquery as cq

class Measures:
    def __init__(self, arm_length_long, arm_length_short, bracket_width, bracket_thickness, chamfer_dist, hole_diameter, hole_depth, rib_width, rib_length, rib_height):
        self.arm_length_long = arm_length_long
        self.arm_length_short = arm_length_short
        self.bracket_width = bracket_width
        self.bracket_thickness = bracket_thickness
        self.chamfer_dist = chamfer_dist
        self.hole_diameter = hole_diameter
        self.hole_depth = hole_depth
        self.rib_width = rib_width
        self.rib_length = rib_length
        self.rib_height = rib_height

class LBracket:
    def __init__(self, workplane, measures):
        self.wp = workplane
        self.m = measures
        self.build()

    def build(self):
        m = self.m
        pts = [
            (0, 0),
            (m.bracket_width, 0),
            (m.bracket_width, m.arm_length_short - m.bracket_width),
            (m.arm_length_long, m.arm_length_short - m.bracket_width),
            (m.arm_length_long, m.arm_length_short),
            (0, m.arm_length_short)
        ]
        base = (
            self.wp
            .polyline(pts)
            .close()
            .extrude(m.bracket_thickness)
        )
        base = (
            base
            .edges('>X and |Z')
            .chamfer(m.chamfer_dist)
            .edges('>Y and |Z')
            .chamfer(m.chamfer_dist)
        )
        rib = (
            base
            .faces('>Z')
            .workplane()
            .center(m.bracket_width/2, m.bracket_width/2)
            .rect(m.rib_width, m.rib_length)
            .extrude(m.rib_height)
        )
        model = base.union(rib)
        model = (
            model
            .faces('>X')
            .workplane()
            .hole(m.hole_diameter, m.hole_depth)
        )
        model = (
            model
            .faces('>Y')
            .workplane()
            .hole(m.hole_diameter, m.hole_depth)
        )
        self.model = model

# Parameters
arm_length_long = 80.0
arm_length_short = 60.0
bracket_width = 20.0
bracket_thickness = 10.0
chamfer_dist = 2.0
hole_diameter = 8.0
hole_depth = bracket_thickness - 2.0
rib_width = bracket_width/2
rib_length = bracket_width/2
rib_height = bracket_thickness/2

measures = Measures(
    arm_length_long,
    arm_length_short,
    bracket_width,
    bracket_thickness,
    chamfer_dist,
    hole_diameter,
    hole_depth,
    rib_width,
    rib_length,
    rib_height,
)

result = LBracket(cq.Workplane('XY'), measures).model

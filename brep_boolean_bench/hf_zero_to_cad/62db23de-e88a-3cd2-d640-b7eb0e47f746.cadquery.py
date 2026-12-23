import cadquery as cq

class Measures:
    def __init__(self, leg_length_x, leg_length_y, leg_width, bracket_thickness, wall_thickness, chamfer, hole_diameter, hole_depth, hole_spacing, rib_width, rib_thickness, rib_height):
        self.leg_length_x = leg_length_x
        self.leg_length_y = leg_length_y
        self.leg_width = leg_width
        self.bracket_thickness = bracket_thickness
        self.wall_thickness = wall_thickness
        self.chamfer = chamfer
        self.hole_diameter = hole_diameter
        self.hole_depth = hole_depth
        self.hole_spacing = hole_spacing
        self.rib_width = rib_width
        self.rib_thickness = rib_thickness
        self.rib_height = rib_height

class LBracketMount:
    def __init__(self, workplane, measures):
        self.wp = workplane
        self.m = measures
        self.model = None
        self.build()

    def build(self):
        m = self.m
        # create outer L profile
        points = [
            (0, 0),
            (m.leg_length_x, 0),
            (m.leg_length_x, m.leg_width),
            (m.wall_thickness, m.leg_width),
            (m.wall_thickness, m.leg_length_y),
            (0, m.leg_length_y)
        ]
        self.model = (
            cq.Workplane("XY")
            .polyline(points)
            .close()
            .extrude(m.bracket_thickness)
            .faces(">Z")
            .shell(-m.wall_thickness)
            .edges()
            .chamfer(m.chamfer)
        )
        # add mounting holes on the outer faces of each leg
        # vertical leg holes (face +X)
        self.model = (
            self.model
            .faces(">X")
            .workplane(centerOption='CenterOfBoundBox')
            .pushPoints([
                (m.leg_width/2, m.wall_thickness + m.hole_spacing/2),
                (m.leg_width/2, m.leg_length_y - m.wall_thickness - m.hole_spacing/2)
            ])
            .cboreHole(m.hole_diameter, m.hole_diameter+1.0, m.hole_depth)
        )
        # horizontal leg holes (face -Y)
        self.model = (
            self.model
            .faces("-Y")
            .workplane(centerOption='CenterOfBoundBox')
            .pushPoints([
                (m.wall_thickness + m.hole_spacing/2, m.leg_width/2),
                (m.leg_length_x - m.wall_thickness - m.hole_spacing/2, m.leg_width/2)
            ])
            .cboreHole(m.hole_diameter, m.hole_diameter+1.0, m.hole_depth)
        )
        # internal ribs for stiffness (inside cavity, on the inner corner)
        rib_profile = (
            cq.Workplane("XY")
            .rect(m.rib_width, m.rib_thickness)
            .extrude(m.rib_height)
        )
        # position ribs inside the cavity at inner corner, offset from walls by wall_thickness
        rib1 = (
            rib_profile
            .translate((m.wall_thickness + m.rib_width/2, m.wall_thickness + m.rib_thickness/2, m.bracket_thickness/2))
        )
        rib2 = (
            rib_profile
            .translate((m.leg_length_x - m.wall_thickness - m.rib_width/2, m.wall_thickness + m.rib_thickness/2, m.bracket_thickness/2))
        )
        rib3 = (
            rib_profile
            .translate((m.wall_thickness + m.rib_width/2, m.leg_length_y - m.wall_thickness - m.rib_thickness/2, m.bracket_thickness/2))
        )
        self.model = self.model.union(rib1).union(rib2).union(rib3)

# Define parameters respecting max dimension 100 units
measures = Measures(
    leg_length_x = 80.0,   # horizontal leg length
    leg_length_y = 70.0,   # vertical leg length
    leg_width = 20.0,      # outer leg width (thickness of each leg)
    bracket_thickness = 10.0,  # depth of the bracket
    wall_thickness = 2.0,
    chamfer = 0.5,
    hole_diameter = 4.0,
    hole_depth = 8.0,
    hole_spacing = 30.0,
    rib_width = 5.0,
    rib_thickness = 3.0,
    rib_height = 8.0
)

result = LBracketMount(cq.Workplane("XY"), measures).model

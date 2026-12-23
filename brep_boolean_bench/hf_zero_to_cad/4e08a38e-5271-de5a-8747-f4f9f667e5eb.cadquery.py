import cadquery as cq

# Parameters
length = 80.0
width = 60.0
height = 10.0
wall_thickness = 2.0
clearance_dia = 5.0
chamfer_dist = 0.6
spline_pts = [
    (0, 0),
    (10, 5),
    (30, 8),
    (50, 5),
    (70, 0)
]

class SplineShell:
    def __init__(self, length, width, height, wall, chamfer, spline_points, clearance):
        self.length = length
        self.width = width
        self.height = height
        self.wall = wall
        self.chamfer = chamfer
        self.spline_points = spline_points
        self.clearance = clearance
    def _profile(self):
        wp = cq.Workplane('XY')
        wp = wp.lineTo(self.length - self.spline_points[-1][0], 0)
        wp = wp.spline(self.spline_points)
        wp = wp.close()
        return wp
    def build(self):
        solid = self._profile().extrude(self.height)
        solid = solid.edges('|Z').chamfer(self.chamfer)
        solid = solid.shell(-self.wall)
        hole_spacing = self.length / 4.0
        hole_positions = [
            (hole_spacing, self.width/2.0),
            (self.length/2.0, self.width/2.0),
            (self.length - hole_spacing, self.width/2.0)
        ]
        solid = (
            solid.faces('>Z')
            .workplane()
            .pushPoints(hole_positions)
            .hole(self.clearance)
        )
        return solid

part = SplineShell(length, width, height, wall_thickness, chamfer_dist, spline_pts, clearance_dia)
result = part.build()
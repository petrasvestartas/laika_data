import cadquery as cq
from types import SimpleNamespace as Measures

def csk_face_hole(self, diameter, csk_diameter, csk_angle, depth=None, offset=None):
    context_solid = self.findSolid()
    if depth is None:
        depth = self.largestDimension()
    if offset is None:
        offset = (0.0, 0.0)
    for face in self.objects:
        if isinstance(face, cq.Face):
            origin = face.Center()
            normal = face.normalAt()
            if normal.normalized() == cq.Vector(0, 0, 1):
                x_dir = cq.Vector(1, 0, 0)
            elif normal.normalized() == cq.Vector(0, 0, -1):
                x_dir = cq.Vector(-1, 0, 0)
            else:
                x_dir = cq.Vector(0, 0, 1).cross(normal)
            plane = cq.Plane(origin, x_dir, normal)
            plane.setOrigin2d(*offset)
            bore_dir = normal.multiply(-1)
            center = plane.toWorldCoords((0, 0, 0))
            hole = cq.Solid.makeCylinder(0.5 * diameter, depth, center, bore_dir)
            csk_radius = 0.5 * csk_diameter
            import math
            csk_height = csk_radius / math.tan(math.radians(0.5 * csk_angle))
            csk = cq.Solid.makeCone(csk_radius, 0.0, csk_height, center, bore_dir)
            csk_hole = hole.fuse(csk)
            context_solid = context_solid.cut(csk_hole)
    return self.newObject([context_solid])

cq.Workplane.csk_face_hole = csk_face_hole

class WallMountBracket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        leg1 = (
            cq.Workplane("XY")
            .rect(m.leg1.width, m.leg1.length)
            .extrude(m.thickness)
        )
        leg2 = (
            cq.Workplane("XY")
            .translate((m.leg1.width/2 - m.leg2.width/2, m.leg1.length/2 - m.leg2.length/2, 0))
            .rect(m.leg2.width, m.leg2.length)
            .extrude(m.thickness)
        )
        base = leg1.union(leg2)
        pocket_solid = (
            cq.Workplane("XY")
            .center(m.pocket.x_offset, m.pocket.y_offset)
            .circle(m.pocket.diameter/2)
            .extrude(m.pocket.depth)
            .translate((0, 0, m.thickness - m.pocket.depth))
        )
        base = base.cut(pocket_solid)
        base = base.faces(">Z").csk_face_hole(
            diameter=m.hole1.diameter,
            csk_diameter=m.hole1.head_diameter,
            csk_angle=m.hole1.head_angle,
            depth=m.thickness,
            offset=(m.hole1.x_offset, m.hole1.y_offset)
        )
        base = base.faces(">Z").csk_face_hole(
            diameter=m.hole2.diameter,
            csk_diameter=m.hole2.head_diameter,
            csk_angle=m.hole2.head_angle,
            depth=m.thickness,
            offset=(m.hole2.x_offset, m.hole2.y_offset)
        )
        base = base.faces(">Z").csk_face_hole(
            diameter=m.hole3.diameter,
            csk_diameter=m.hole3.head_diameter,
            csk_angle=m.hole3.head_angle,
            depth=m.thickness,
            offset=(m.hole3.x_offset, m.hole3.y_offset)
        )
        base = base.edges("|Z").chamfer(m.chamfer)
        self.model = base

def make_measures():
    return Measures(
        leg1=Measures(width=20.0, length=70.0),
        leg2=Measures(width=15.0, length=50.0),
        thickness=10.0,
        chamfer=0.5,
        pocket=Measures(x_offset=5.0, y_offset=5.0, diameter=22.0, depth=5.0),
        hole1=Measures(x_offset=10.0, y_offset=55.0, diameter=4.5, head_diameter=9.0, head_angle=90.0),
        hole2=Measures(x_offset=10.0, y_offset=15.0, diameter=4.5, head_diameter=9.0, head_angle=90.0),
        hole3=Measures(x_offset=-12.5, y_offset=20.0, diameter=4.5, head_diameter=9.0, head_angle=90.0)
    )

meas = make_measures()
bracket = WallMountBracket(cq.Workplane("XY"), meas)
result = bracket.model
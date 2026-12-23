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
            csk_height = csk_radius / __import__('math').tan(__import__('math').radians(0.5 * csk_angle))
            csk = cq.Solid.makeCone(csk_radius, 0.0, csk_height, center, bore_dir)
            csk_hole = hole.fuse(csk)
            context_solid = context_solid.cut(csk_hole)
    return self.newObject([context_solid])

cq.Workplane.csk_face_hole = csk_face_hole

class WallMountCradle:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        base = (
            cq.Workplane('XY')
            .rect(m.base_width, m.base_height)
            .extrude(m.base_depth)
        )
        groove = (
            base.faces('>Z')
            .workplane(centerOption='CenterOfMass')
            .center(0, m.base_height/2 - m.groove_radius)
            .circle(m.groove_radius)
            .cutBlind(m.groove_depth)
        )
        notches = (
            groove
            .faces('>Z')
            .workplane(centerOption='CenterOfMass')
            .rect(m.notch_width, m.notch_height)
            .cutBlind(m.notch_depth)
        )
        holes = (
            notches
            .faces('>X')
            .workplane(centerOption='CenterOfMass')
            .rarray(m.hole_spacing, 0, m.hole_count, 1)
            .csk_face_hole(
                diameter=m.hole_dia,
                csk_diameter=m.head_dia,
                csk_angle=m.head_angle,
                depth=m.base_depth + 1,
                offset=(0,0)
            )
        )
        result_body = (
            holes
            .edges('|Z')
            .fillet(m.edge_fillet)
        )
        self.model = result_body

measures = Measures(
    base_width=80,
    base_height=30,
    base_depth=10,
    groove_radius=12,
    groove_depth=3,
    notch_width=20,
    notch_height=5,
    notch_depth=2,
    hole_spacing=30,
    hole_count=2,
    hole_dia=4,
    head_dia=8,
    head_angle=90,
    edge_fillet=1.0
)

part = WallMountCradle(cq.Workplane('XY'), measures)
result = part.model
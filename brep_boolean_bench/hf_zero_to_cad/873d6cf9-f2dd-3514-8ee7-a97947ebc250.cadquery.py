import cadquery as cq
from types import SimpleNamespace as Measures
from math import tan, radians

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
            csk_height = csk_radius / tan(radians(0.5 * csk_angle))
            csk = cq.Solid.makeCone(csk_radius, 0.0, csk_height, center, bore_dir)
            csk_hole = hole.fuse(csk)
            context_solid = context_solid.cut(csk_hole)
    return self.newObject([context_solid])

cq.Workplane.csk_face_hole = csk_face_hole

class WallMountPlate:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .rect(m.plate.width, m.plate.height)
            .extrude(m.plate.thickness)
        )
        base = base.edges("|Z").chamfer(m.chamfer.distance)
        boss = (
            base.faces(">Z").workplane()
            .rect(m.boss.width, m.boss.depth)
            .extrude(m.boss.height)
        )
        tab = (
            base.faces("<Y").workplane(offset=m.tab.offset)
            .rect(m.tab.width, m.tab.thickness)
            .extrude(m.tab.height)
        )
        model = base.union(boss).union(tab)
        holes = (
            model.faces(">Z").workplane()
            .pushPoints(m.hole.positions)
            .csk_face_hole(
                diameter=m.hole.diameter,
                csk_diameter=m.hole.csk_diameter,
                csk_angle=m.hole.csk_angle,
                depth=m.hole.depth,
                offset=(0,0)
            )
        )
        self.model = model.union(holes)

measures = Measures(
    plate=Measures(width=80.0, height=60.0, thickness=6.0),
    boss=Measures(width=30.0, depth=20.0, height=4.0),
    tab=Measures(width=20.0, thickness=5.0, height=6.0, offset=0.0),
    chamfer=Measures(distance=3.0),
    hole=Measures(
        diameter=5.0,
        csk_diameter=9.0,
        csk_angle=30.0,
        depth=6.0,
        positions=[(-10,0),(10,0)]
    )
)

result = WallMountPlate(cq.Workplane("XY"), measures).model

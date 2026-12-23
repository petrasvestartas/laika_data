import cadquery as cq
from types import SimpleNamespace as Measures

def countersink_hole(self, diameter, csk_diameter, csk_angle, depth=None, offset=(0,0)):
    context_solid = self.findSolid()
    if depth is None:
        depth = self.largestDimension()
    for face in self.objects:
        if isinstance(face, cq.Face):
            origin = face.Center()
            normal = face.normalAt()
            if normal.normalized() == cq.Vector(0,0,1):
                x_dir = cq.Vector(1,0,0)
            elif normal.normalized() == cq.Vector(0,0,-1):
                x_dir = cq.Vector(-1,0,0)
            else:
                x_dir = cq.Vector(0,0,1).cross(normal)
            plane = cq.Plane(origin, x_dir, normal)
            plane.setOrigin2d(*offset)
            bore_dir = normal.multiply(-1)
            center = plane.toWorldCoords((0,0,0))
            hole = cq.Solid.makeCylinder(0.5*diameter, depth, center, bore_dir)
            csk_radius = 0.5*csk_diameter
            csk_height = csk_radius / __import__('math').tan(__import__('math').radians(0.5*csk_angle))
            csk = cq.Solid.makeCone(csk_radius, 0.0, csk_height, center, bore_dir)
            csk_hole = hole.fuse(csk)
            context_solid = context_solid.cut(csk_hole)
    return self.newObject([context_solid])

cq.Workplane.countersink_hole = countersink_hole

class FlowMeterBracket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        outer = (
            cq.Workplane("XZ")
            .rect(m.outer.back_width, m.outer.back_height)
            .workplane(offset=m.outer.depth)
            .transformed(offset=(0, m.outer.front_height_offset, 0))
            .transformed(rotate=(-m.outer.front_angle, 0, 0))
            .rect(m.outer.front_width, m.outer.front_height)
            .loft()
            .edges("not |X").chamfer(m.chamfer)
        )
        inner = (
            cq.Workplane("XZ")
            .rect(m.inner.back_width, m.inner.back_height)
            .workplane(offset=m.inner.depth)
            .transformed(offset=(0, m.inner.front_height_offset, 0))
            .transformed(rotate=(-m.inner.front_angle, 0, 0))
            .rect(m.inner.front_width, m.inner.front_height)
            .loft()
        )
        shell = outer.cut(inner)
        bracket_with_hole = (
            shell
            .faces(">Y")
            .countersink_hole(
                diameter=m.mount.hole_diameter,
                csk_diameter=m.mount.head_diameter,
                csk_angle=m.mount.head_angle,
                offset=(0,0)
            )
        )
        slot_base = (
            cq.Workplane("XZ")
            .workplane(offset=m.outer.depth/2)
            .rect(m.slot.width, m.slot.height)
            .extrude(m.outer.depth)
        )
        slot_pattern = slot_base.rarray(m.slot.spacing, 0, m.slot.count, 1).union()
        self.model = bracket_with_hole.cut(slot_pattern)

m = Measures(
    outer=Measures(
        back_width=80,
        back_height=60,
        depth=15,
        front_width=78,
        front_height=55,
        front_height_offset=0,
        front_angle=10
    ),
    inner=Measures(
        back_width=70,
        back_height=50,
        depth=13,
        front_width=68,
        front_height=45,
        front_height_offset=0,
        front_angle=10
    ),
    chamfer=0.8,
    mount=Measures(
        hole_diameter=6,
        head_diameter=12,
        head_angle=90
    ),
    slot=Measures(
        width=4,
        height=12,
        spacing=20,
        count=3
    )
)

result = FlowMeterBracket(cq.Workplane("XZ"), m).model
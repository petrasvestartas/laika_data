import cadquery as cq
from types import SimpleNamespace as Measures

class WallMountLatch:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
        self.model = self.latch

    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .rect(m.base_width, m.base_height)
            .extrude(m.thickness)
        )
        arm = (
            cq.Workplane("XY")
            .transformed(offset=(0, m.base_height/2 + m.arm_width/2, m.thickness/2))
            .rect(m.arm_length, m.arm_width)
            .extrude(m.thickness)
        )
        latch = base.union(arm)
        latch = (
            latch
            .faces("<Z")
            .workplane(centerOption='CenterOfMass')
            .hole(m.pin_diameter)
        )
        hole_spacing = m.base_width * 0.6
        latch = (
            latch
            .faces("<Z")
            .workplane(centerOption='CenterOfMass')
            .pushPoints([
                (-hole_spacing/2, -m.base_height/4),
                ( hole_spacing/2, -m.base_height/4),
                (0, -m.base_height/2 + m.mount_hole_offset)
            ])
            .hole(m.mount_hole_diameter)
        )
        latch = (
            latch
            .edges('((>X) or (<X)) and |Z')
            .fillet(m.fillet_radius)
        )
        self.latch = latch

m = Measures(
    base_width=80.0,
    base_height=30.0,
    thickness=8.0,
    arm_length=40.0,
    arm_width=12.0,
    pin_diameter=6.0,
    mount_hole_diameter=4.5,
    mount_hole_offset=5.0,
    fillet_radius=0.8,
)

result = WallMountLatch(cq.Workplane("XY"), m).model
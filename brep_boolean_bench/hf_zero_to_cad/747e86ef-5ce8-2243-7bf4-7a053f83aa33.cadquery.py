import cadquery as cq
from types import SimpleNamespace as Measures

class ConduitClip:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .rect(m.clip_width, m.clip_height)
            .extrude(m.clip_thickness)
        )
        latch = (
            cq.Workplane("XY")
            .center(m.clip_width / 2 + m.latch_length / 2, 0)
            .rect(m.latch_length, m.latch_width)
            .extrude(m.latch_thickness)
        )
        body = base.union(latch)
        body = (
            body
            .faces(">Z")
            .workplane()
            .hole(m.hole_diameter)
        )
        mount_y = 0
        mount_points = [
            (-m.mount_hole_spacing / 2, mount_y),
            (m.mount_hole_spacing / 2, mount_y)
        ]
        body = (
            body
            .faces("<Z")
            .workplane()
            .pushPoints(mount_points)
            .hole(m.mount_hole_diameter)
        )
        body = body.edges("|Z").chamfer(m.chamfer_dist)
        self.model = body

measures = Measures(
    clip_width=80,
    clip_height=30,
    clip_thickness=6,
    latch_length=15,
    latch_width=10,
    latch_thickness=4,
    hole_diameter=8,
    mount_hole_diameter=4,
    mount_hole_spacing=50,
    chamfer_dist=2
)

result = ConduitClip(cq.Workplane("XY"), measures).model
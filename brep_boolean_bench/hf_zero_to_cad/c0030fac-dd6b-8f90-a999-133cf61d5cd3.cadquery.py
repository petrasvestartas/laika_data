import cadquery as cq
import copy
from types import SimpleNamespace as Measures

class FlangedXMountSocket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = copy.deepcopy(measures)
        self.build()

    def build(self):
        m = self.measures
        outer_body = (
            cq.Workplane("XY")
            .circle(m.flange_radius)
            .extrude(m.socket_depth + m.lip_height)
        )
        lip = (
            cq.Workplane("XY")
            .circle(m.lip_radius)
            .extrude(m.lip_height)
            .translate((0, 0, m.socket_depth))
        )
        body_with_lip = outer_body.union(lip)
        inner_bore = (
            cq.Workplane("XY")
            .circle(m.inner_radius)
            .extrude(m.socket_depth + m.lip_height + 1)
        )
        socket_solid = body_with_lip.cut(inner_bore)
        socket_solid = (
            socket_solid
            .edges("(>Z and >X) or (>Z and <X)")
            .chamfer(m.lip_chamfer)
        )
        result_solid = (
            socket_solid
            .faces(">Z")
            .workplane()
            .polarArray(radius=m.flange_radius - m.hole_offset, startAngle=0, count=m.hole_count, angle=360)
            .hole(m.hole_diameter)
        )
        self.model = result_solid

measures = Measures(
    inner_radius = 20.0,
    flange_radius = 40.0,
    lip_radius = 45.0,
    socket_depth = 30.0,
    lip_height = 10.0,
    lip_chamfer = 2.0,
    hole_diameter = 5.0,
    hole_count = 8,
    hole_offset = 5.0,
)

result = FlangedXMountSocket(cq.Workplane("XY"), measures).model

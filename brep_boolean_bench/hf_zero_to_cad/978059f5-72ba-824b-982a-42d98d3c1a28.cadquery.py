import cadquery as cq
from types import SimpleNamespace as Measures
import copy
from math import tan, radians, cos, sin

class XMountSocket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = copy.deepcopy(measures)
        self.build()

    def build(self):
        m = self.measures
        inner_radius = m.inner_diameter / 2.0
        outer_radius = inner_radius + m.wall_thickness
        lip_outer_radius = outer_radius + m.lip_radius
        taper_delta = m.socket_depth * tan(radians(m.taper_angle))
        pts = [
            (lip_outer_radius, 0),
            (lip_outer_radius, m.lip_height),
            (outer_radius, m.lip_height),
            (outer_radius, m.socket_depth),
            (inner_radius, m.socket_depth),
            (inner_radius, 0)
        ]
        shell = (
            cq.Workplane('XY')
            .polyline(pts)
            .close()
            .revolve(360)
        )
        taper_cone = cq.Solid.makeCone(inner_radius, inner_radius - taper_delta, m.socket_depth)
        body = shell.cut(taper_cone)
        hole_positions = []
        radius_from_center = (outer_radius + inner_radius) / 2.0
        for ang in [0, 90, 180, 270]:
            rad = radians(ang)
            x = radius_from_center * cos(rad)
            y = radius_from_center * sin(rad)
            hole_positions.append((x, y))
        body = (
            body
            .faces('<Z')
            .workplane()
            .pushPoints(hole_positions)
            .hole(m.mount_hole_diameter)
        )
        body = body.edges('>Z').chamfer(m.lip_chamfer)
        self.model = body

def make_measures():
    return Measures(
        inner_diameter=30.0,
        wall_thickness=5.0,
        lip_height=6.0,
        lip_radius=4.0,
        socket_depth=45.0,
        taper_angle=8.0,
        mount_hole_diameter=4.0,
        lip_chamfer=0.8
    )

socket = XMountSocket(cq.Workplane('XY'), make_measures())
result = socket.model

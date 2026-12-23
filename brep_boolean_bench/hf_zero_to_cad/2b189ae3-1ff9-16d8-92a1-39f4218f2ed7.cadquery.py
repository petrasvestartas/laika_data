import cadquery as cq
import copy
from types import SimpleNamespace as Measures

class PressedSensorHousing:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = copy.deepcopy(measures)
        self.build()

    def build(self):
        m = self.measures
        shell = cq.Workplane("XY").box(m.outer_width, m.outer_depth, m.total_height, centered=[True, True, False])
        cavity = (
            cq.Workplane("XY")
            .box(m.inner_width, m.inner_depth, m.inner_height, centered=[True, True, False])
            .translate((0, 0, m.wall_thickness))
        )
        socket_profile = (
            cq.Workplane("YZ")
            .polyline([
                (0, 0),
                (0, m.socket_height),
                (m.socket_width / 2, m.socket_height),
                (m.socket_width / 2, 0)
            ])
            .close()
            .revolve(angleDegrees=360, axisStart=(0, 0, 0), axisEnd=(0, 0, 1))
        )
        socket = socket_profile.translate((m.outer_width / 2 - m.wall_thickness, 0, m.socket_depth))
        gasket_groove = (
            cq.Workplane("XY")
            .cylinder(m.gasket_depth, m.inner_width - 2 * m.wall_thickness, centered=[True, True, False])
            .translate((0, 0, m.total_height - m.gasket_depth))
        )
        housing = (
            shell
            .cut(cavity)
            .cut(socket)
            .cut(gasket_groove)
        )
        points = [
            ( m.mount_offset,  m.mount_offset),
            (-m.mount_offset,  m.mount_offset),
            ( m.mount_offset, -m.mount_offset),
            (-m.mount_offset, -m.mount_offset)
        ]
        housing = (
            housing
            .faces(">Z")
            .workplane()
            .pushPoints(points)
            .cskHole(m.mount_hole_dia, m.mount_hole_csk_dia, m.mount_hole_csk_angle, depth=m.total_height)
        )
        housing = housing.faces(">Z").edges().chamfer(m.outer_chamfer)
        self.model = housing

measures = Measures(
    outer_width = 80.0,
    outer_depth = 90.0,
    total_height = 30.0,
    wall_thickness = 3.0,
    inner_width = 70.0,
    inner_depth = 80.0,
    inner_height = 24.0,
    socket_width = 18.0,
    socket_height = 4.0,
    socket_depth = 5.0,
    gasket_depth = 1.5,
    mount_offset = 25.0,
    mount_hole_dia = 3.0,
    mount_hole_csk_dia = 5.0,
    mount_hole_csk_angle = 90,
    outer_chamfer = 1.0
)

result = PressedSensorHousing(cq.Workplane("XY"), measures).model
import cadquery as cq
from types import SimpleNamespace as Measures

# Global parameters (max dimension 100 units = 10 cm)
socket_width = 60.0
socket_depth = 40.0
socket_height = 30.0
wall_thickness = 5.0
corner_chamfer = 2.0
mount_hole_dia = 4.0
mount_hole_offset = 10.0
rib_width = 8.0
rib_height = 5.0
rib_offset = wall_thickness + 5.0

class XMountSocket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        # Outer block
        outer = (
            cq.Workplane("XY")
            .center(-0.5 * m.width, -0.5 * m.depth)
            .polyline([
                (0, 0),
                (m.width, 0),
                (m.width, m.depth),
                (0, m.depth),
                (0, 0)
            ])
            .close()
            .extrude(m.height)
        )
        # Inner cavity
        cavity = (
            cq.Workplane("XY")
            .center(-0.5 * (m.width - 2 * m.wall), -0.5 * (m.depth - 2 * m.wall))
            .rect(m.width - 2 * m.wall, m.depth - 2 * m.wall)
            .extrude(- (m.height - m.wall))
        )
        body = outer.cut(cavity)
        # Rib cutout inside cavity
        rib = (
            cq.Workplane("XY")
            .center(-0.5 * (m.width - 2 * m.wall) + m.rib_offset,
                    -0.5 * (m.depth - 2 * m.wall) + m.rib_offset)
            .rect(m.rib_width, m.rib_height)
            .extrude(- (m.height - m.wall))
        )
        body = body.cut(rib)
        # Chamfer inner bottom corner edges
        body = (
            body.edges("(<Z and >X) or (<Z and >Y)")
                .chamfer(m.corner_chamfer)
        )
        # Mounting holes (four corners)
        hole_pts = [
            (-0.5 * m.width + m.mount_offset, -0.5 * m.depth + m.mount_offset),
            (-0.5 * m.width + m.mount_offset,  0.5 * m.depth - m.mount_offset),
            ( 0.5 * m.width - m.mount_offset, -0.5 * m.depth + m.mount_offset),
            ( 0.5 * m.width - m.mount_offset,  0.5 * m.depth - m.mount_offset)
        ]
        for (hx, hy) in hole_pts:
            hole = (
                cq.Workplane("XY")
                .center(hx, hy)
                .circle(0.5 * m.mount_hole_dia)
                .extrude(m.height + 2)
            )
            body = body.cut(hole)
        self.model = body

# Measures container
measures = Measures(
    width = socket_width,
    depth = socket_depth,
    height = socket_height,
    wall = wall_thickness,
    corner_chamfer = corner_chamfer,
    mount_hole_dia = mount_hole_dia,
    mount_offset = mount_hole_offset,
    rib_width = rib_width,
    rib_height = rib_height,
    rib_offset = rib_offset
)

result = XMountSocket(cq.Workplane("XY"), measures).model
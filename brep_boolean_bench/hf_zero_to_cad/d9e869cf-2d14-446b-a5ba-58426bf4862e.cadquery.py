import cadquery as cq
from types import SimpleNamespace as Measures

# Parameters (max 100 units)
base_width = 60.0
base_depth = 40.0
base_thickness = 6.0
socket_outer_diameter = 30.0
socket_inner_diameter = 20.0
socket_length = 25.0
shoulder_height = 8.0
fillet_radius = 2.0  # radius of curved shoulder
outer_chamfer = 1.0
mounting_hole_diameter = 4.0
mounting_hole_offset = 7.0

class XMountSocket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        # Base plate solid
        base = (
            cq.Workplane("XY")
            .center(-0.5 * m.base_width, -0.5 * m.base_depth)
            .rect(m.base_width, m.base_depth)
            .extrude(m.base_thickness)
            .edges("|Z")
            .chamfer(m.outer_chamfer)
        )
        total_height = m.base_thickness + m.shoulder_height + m.socket_length
        inner_radius = m.socket_inner_diameter / 2
        outer_radius = m.socket_outer_diameter / 2
        # Outer cylinder profile
        outer_profile = (
            cq.Workplane("XZ")
            .moveTo(0, 0)
            .lineTo(0, total_height)
            .lineTo(outer_radius, total_height)
            .close()
        )
        outer_socket = outer_profile.revolve()
        # Inner cavity profile with curved shoulder
        inner_profile = (
            cq.Workplane("XZ")
            .moveTo(0, 0)
            .lineTo(0, total_height - m.fillet_radius)
            .threePointArc(
                (inner_radius, total_height - m.fillet_radius + m.fillet_radius),
                (outer_radius, total_height)
            )
            .close()
        )
        inner_socket = inner_profile.revolve()
        socket_cavity = outer_socket.cut(inner_socket)
        # Subtract socket from base
        body = base.cut(socket_cavity)
        # Create mounting holes as cylinders placed at four corners of a reduced rectangle
        holes = (
            cq.Workplane("XY")
            .center(-0.5 * m.base_width + m.mounting_hole_offset, -0.5 * m.base_depth + m.mounting_hole_offset)
            .rect(
                m.base_width - 2 * m.mounting_hole_offset,
                m.base_depth - 2 * m.mounting_hole_offset,
                forConstruction=True,
            )
            .vertices()
            .circle(m.mounting_hole_diameter / 2)
            .extrude(m.base_thickness * 2)
        )
        self.model = body.cut(holes)

measures = Measures(
    base_width=base_width,
    base_depth=base_depth,
    base_thickness=base_thickness,
    socket_outer_diameter=socket_outer_diameter,
    socket_inner_diameter=socket_inner_diameter,
    socket_length=socket_length,
    shoulder_height=shoulder_height,
    fillet_radius=fillet_radius,
    outer_chamfer=outer_chamfer,
    mounting_hole_diameter=mounting_hole_diameter,
    mounting_hole_offset=mounting_hole_offset,
)

result = XMountSocket(cq.Workplane("XY"), measures).model
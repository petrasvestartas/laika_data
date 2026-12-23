import cadquery as cq
import copy
from types import SimpleNamespace as Measures

# Helper to combine multiple wires into a single profile
def combine_wires(self):
    wires = [obj for obj in self.objects if isinstance(obj, cq.Wire)]
    if len(wires) < 2:
        return self
    extrude_dir = wires[0].normal()
    combined = cq.Workplane('XY')
    for wire in wires:
        combined = combined.add(wire).toPending().extrude(1)
    combined = combined.combine()
    face = combined.faces(cq.DirectionMinMaxSelector(extrude_dir, directionMax=False)).wires()
    return face

cq.Workplane.combine_wires = combine_wires

class XMountSocket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = copy.deepcopy(measures)
        self.build()

    def build(self):
        m = self.measures
        # Outer block (socket body)
        outer = (
            cq.Workplane('XY')
            .center(-0.5 * m.body_width, -0.5 * m.body_depth)
            .polyline([
                (0, 0),
                (m.body_width, 0),
                (m.body_width, m.body_depth),
                (0, m.body_depth),
                (0, 0)
            ])
            .close()
        )
        # Inner cavity matching X‑Mount plug cross‑section with rounded interior corner
        cavity = (
            cq.Workplane('XY')
            .center(-0.5 * m.cavity_width, -0.5 * m.cavity_depth)
            .polyline([
                (0, m.cavity_depth - m.inner_radius),
                (0, m.inner_radius),
                (m.inner_radius, 0),
                (m.cavity_width - m.inner_radius, 0),
                (m.cavity_width, m.inner_radius),
                (m.cavity_width, m.cavity_depth - m.inner_radius),
                (m.cavity_width - m.inner_radius, m.cavity_depth),
                (m.inner_radius, m.cavity_depth),
                (0, m.cavity_depth - m.inner_radius)
            ])
            .close()
        )
        # Combine outer and cavity wires, then extrude to create solid with wall thickness
        socket_body = (
            cq.Workplane('XY')
            .add(outer)
            .add(cavity)
            .combine_wires()
            .toPending()
            .extrude(m.socket_height)
        )
        # Cut the inner cavity to create the hollow space
        socket = socket_body.cut(
            cq.Workplane('XY')
            .center(-0.5 * m.cavity_width, -0.5 * m.cavity_depth)
            .polyline([
                (0, m.cavity_depth - m.inner_radius),
                (0, m.inner_radius),
                (m.inner_radius, 0),
                (m.cavity_width - m.inner_radius, 0),
                (m.cavity_width, m.inner_radius),
                (m.cavity_width, m.cavity_depth - m.inner_radius),
                (m.cavity_width - m.inner_radius, m.cavity_depth),
                (m.inner_radius, m.cavity_depth),
                (0, m.cavity_depth - m.inner_radius)
            ])
            .close()
            .extrude(m.socket_height)
        )
        # Fillet outer edges for safety
        socket = socket.edges('>Z and (|X or |Y)').fillet(m.outer_fillet)
        # Add countersunk M4 mounting hole on top face
        socket = (
            socket.faces('>Z')
            .workplane(centerOption='CenterOfMass')
            .center(m.hole_offset_x, m.hole_offset_y)
            .cskHole(m.m4_dia, m.csk_dia, m.csk_angle, m.m4_depth)
        )
        self.model = socket

# Define measures using the scaling convention (max 100 units)
measures = Measures(
    body_width = 80.0,      # overall socket width
    body_depth = 60.0,      # overall socket depth
    socket_height = 20.0,   # total height of socket block
    cavity_width = 50.0,    # width of plug cavity
    cavity_depth = 40.0,    # depth of plug cavity
    inner_radius = 5.0,     # rounded interior corner radius
    outer_fillet = 2.0,     # fillet on outer edges
    m4_dia = 4.0,           # M4 shaft diameter
    csk_dia = 7.0,          # countersink diameter
    csk_angle = 90,         # 90 degree countersink
    m4_depth = 5.0,         # depth of through hole for M4 screw
    hole_offset_x = 0.0,    # hole centered in X
    hole_offset_y = 0.0     # hole centered in Y
)

result = XMountSocket(cq.Workplane('XY'), measures).model

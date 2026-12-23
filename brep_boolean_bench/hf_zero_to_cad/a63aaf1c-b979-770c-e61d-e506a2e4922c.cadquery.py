import cadquery as cq
from types import SimpleNamespace as Measures

class FootAdjuster:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()

    def build(self):
        m = self.measures
        plate = (
            cq.Workplane("XY")
            .center(-0.5 * m.plate.width, -0.5 * m.plate.depth)
            .rect(m.plate.width, m.plate.depth)
            .extrude(-m.plate.thickness)
            .edges("|Z")
            .chamfer(m.plate.chamfer)
        )
        socket_cut = (
            cq.Workplane("XY")
            .center(-0.5 * m.xmount_socket.width, -0.5 * m.xmount_socket.depth)
            .rect(m.xmount_socket.width, m.xmount_socket.depth)
            .extrude(-m.xmount_socket.height)
        )
        plate_with_socket = plate.cut(socket_cut)
        central_hole = (
            cq.Workplane("XY")
            .center(0, 0)
            .circle(m.thread.minor_diameter / 2)
            .extrude(-m.plate.thickness)
        )
        post = (
            cq.Workplane("XY")
            .center(0, 0)
            .circle(m.thread.major_diameter / 2)
            .extrude(m.post.length)
            .translate((0, 0, -0.5 * m.plate.thickness))
        )
        helix_path = cq.Wire.makeHelix(pitch=m.thread.pitch, height=m.knob.height + m.post.length, radius=m.thread.major_diameter / 2 + 0.5)
        thread_profile = cq.Workplane("XY").polygon(3, m.thread.minor_diameter / 2 + 0.5).wire()
        thread = thread_profile.sweep(helix_path)
        knob = (
            cq.Workplane("XY")
            .center(0, 0)
            .circle(m.knob.diameter / 2)
            .extrude(m.knob.height)
            .translate((0, 0, -0.5 * m.plate.thickness + m.post.length))
            .edges(">Z")
            .chamfer(m.knob.chamfer)
        )
        assembly = (
            plate_with_socket
            .cut(central_hole)
            .union(post)
            .union(thread)
            .union(knob)
        )
        self.model = assembly

measures = Measures(
    plate = Measures(
        width = 80,
        depth = 60,
        thickness = 5,
        chamfer = 1,
    ),
    xmount_socket = Measures(
        width = 30,
        depth = 30,
        height = 10,
    ),
    post = Measures(
        length = 20,
    ),
    thread = Measures(
        major_diameter = 11,
        minor_diameter = 9,
        pitch = 2,
    ),
    knob = Measures(
        diameter = 20,
        height = 15,
        chamfer = 0.5,
    ),
)

result = FootAdjuster(cq.Workplane("XY"), measures).model
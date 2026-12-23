import cadquery as cq
import copy

class Measures:
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

m = Measures(
    width = 80.0,
    depth = 80.0,
    height = 30.0,
    rib_count = 3,
    rib_width = 1.5,
    rib_spacing = 2.5,
    rib_height = 10.0,
    bevel_chamfer = 2.0,
)

class XMountSocket:
    def __init__(self, workplane, measures):
        self.w = workplane
        self.meas = copy.deepcopy(measures)
        self.build()
        self.model = self.w.newObject([self.part])

    def build(self):
        m = self.meas
        outer_radius = m.width / 2.0
        total_rib_radial = m.rib_count * (m.rib_width + m.rib_spacing)
        inner_cavity_radius = outer_radius - total_rib_radial
        base = (
            cq.Workplane("XY")
            .box(m.width, m.depth, m.height, centered=True)
        )
        cavity = (
            cq.Workplane("XY")
            .circle(inner_cavity_radius)
            .extrude(m.height, both=True)
        )
        part = base.cut(cavity)
        for i in range(m.rib_count):
            inner_r = inner_cavity_radius + i * (m.rib_width + m.rib_spacing)
            outer_r = inner_r + m.rib_width
            rib = (
                cq.Workplane("XY")
                .circle(outer_r)
                .extrude(m.rib_height, both=True)
                .cut(
                    cq.Workplane("XY")
                    .circle(inner_r)
                    .extrude(m.rib_height, both=True)
                )
            )
            part = part.union(rib)
        solid = part.edges(">Z").chamfer(m.bevel_chamfer).val()
        self.part = solid

socket = XMountSocket(cq.Workplane("XY"), m)
result = socket.model

import cadquery as cq

class Measures:
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

class XMountSocket:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        outer = (
            cq.Workplane('XY')
            .circle(m.outer_radius)
            .extrude(m.body_height)
        )
        inner_radius = m.outer_radius - m.wall_thickness
        outer = outer.cut(
            cq.Workplane('XY')
            .circle(inner_radius)
            .extrude(m.body_height)
        )
        boss_radius = inner_radius + m.boss_overlap
        boss = (
            cq.Workplane('XY')
            .circle(boss_radius)
            .extrude(m.boss_height)
        )
        model = outer.union(boss.translate((0, 0, m.body_height - m.boss_height)))
        rib_base = (
            cq.Workplane('XZ')
            .center(inner_radius - m.rib_width/2, 0)
            .rect(m.rib_width, m.rib_height)
            .extrude(m.wall_thickness)
        )
        ribs = rib_base
        for i in range(1, m.rib_count):
            angle = 360.0 / m.rib_count * i
            ribs = ribs.union(rib_base.rotate((0,0,0), (0,0,1), angle))
        model = model.union(ribs)
        model = model.edges('>Z').chamfer(m.chamfer)
        model = model.faces('>Z').cboreHole(m.washer_hole_dia, m.washer_seat_dia, m.washer_seat_depth)
        model = model.faces('>Z').cskHole(m.set_screw_dia, m.set_screw_depth, m.set_screw_csk_dia, m.set_screw_csk_angle)
        self.result = model

m = Measures(
    outer_radius=30,
    wall_thickness=5,
    body_height=40,
    boss_overlap=0.5,
    boss_height=15,
    rib_count=6,
    rib_width=2,
    rib_height=6,
    chamfer=1,
    set_screw_dia=4,
    set_screw_depth=8,
    set_screw_csk_dia=8,
    set_screw_csk_angle=90,
    washer_hole_dia=6,
    washer_seat_dia=12,
    washer_seat_depth=2,
)

socket = XMountSocket(cq.Workplane('XY'), m)
result = socket.result
import cadquery as cq
import copy
from types import SimpleNamespace as Measures

class HeatSinkFin:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = copy.deepcopy(measures)
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane('XY')
            .center(-0.5 * m.base.width, -0.5 * m.base.depth)
            .rect(m.base.width, m.base.depth, centered=False)
            .extrude(m.base.height)
            .edges('|Z')
            .chamfer(m.base.chamfer)
        )
        socket_cut = (
            cq.Workplane('XY')
            .center(0, 0)
            .rect(m.socket.width, m.socket.depth)
            .extrude(-m.socket.height)
            .translate((0, 0, m.base.height))
        )
        base = base.cut(socket_cut)
        rib_profile = (
            cq.Workplane('XY')
            .rect(m.rib.thickness, m.rib.height)
            .extrude(m.rib.height)
            .translate((0, 0, m.base.height))
        )
        start_x = -0.5 * m.base.width + m.rib.margin + 0.5 * m.rib.thickness
        ribs = rib_profile.translate((start_x, 0, 0))
        for i in range(1, m.rib.count):
            offset = start_x + i * (m.rib.thickness + m.rib.spacing)
            ribs = ribs.union(rib_profile.translate((offset, 0, 0)))
        self.model = base.union(ribs)

base_meas = Measures(width=80, depth=60, height=8, chamfer=1)
socket_meas = Measures(width=30, depth=20, height=6)
rib_meas = Measures(count=6, thickness=2, height=30, margin=5)
rib_meas.spacing = (base_meas.width - 2 * rib_meas.margin - rib_meas.count * rib_meas.thickness) / (rib_meas.count - 1)

measures = Measures(base=base_meas, socket=socket_meas, rib=rib_meas)

result = HeatSinkFin(cq.Workplane('XY'), measures).model
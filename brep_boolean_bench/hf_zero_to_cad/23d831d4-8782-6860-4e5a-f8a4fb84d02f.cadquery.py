import cadquery as cq
import copy
from math import radians

def combine_wires(self):
    wires = [obj for obj in self.objects if isinstance(obj, cq.Wire)]
    if len(wires) < 2:
        return self
    face = cq.Face.makeFromWires(wires[0])
    temp = cq.Workplane('XY').add(face).workplane()
    for wire in wires:
        temp = temp.add(wire).toPending().extrude(0.01)
    combined = temp.combine().faces('>Z').wires()
    return combined

cq.Workplane.combine_wires = combine_wires

class Measures:
    pass

m = Measures()
m.base_width = 80.0
m.base_depth = 50.0
m.base_height = 10.0
m.base_corner = 5.0
m.base_chamfer = 1.0
m.joint_radius = 15.0
m.joint_length = 30.0
m.boss_radius = 20.0
m.boss_height = 8.0
m.socket_width = 30.0
m.socket_depth = 12.0
m.socket_height = 8.0
m.socket_chamfer = 0.8
m.socket_offset = 5.0
m.rib_thickness = 3.0
m.rib_width = 20.0
m.rib_height = 5.0

class UniversalJointHousing:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = copy.deepcopy(measures)
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane('XY')
            .center(-0.5*m.base_width, -0.5*m.base_depth)
            .polyline([
                (0, 0),
                (m.base_width, 0),
                (m.base_width, m.base_depth),
                (0, m.base_depth),
                (0, 0)
            ])
            .close()
            .extrude(m.base_height)
            .edges('|Z')
            .fillet(m.base_corner)
            .edges('>Z')
            .chamfer(m.base_chamfer)
        )
        base = base.faces('>Z').workplane().hole(2*m.joint_radius, m.joint_length)
        boss = (
            cq.Workplane('XY')
            .center(0, 0)
            .circle(m.boss_radius)
            .extrude(m.boss_height)
            .translate((0, 0, m.base_height))
        )
        socket_cut = (
            cq.Workplane('XY')
            .center(0, -0.5*m.base_depth + m.socket_offset)
            .box(m.socket_width, m.socket_depth, m.socket_height, centered=(True, False, True))
        )
        base = base.cut(socket_cut)
        rib = (
            cq.Workplane('XY')
            .center(-0.25*m.base_width, -0.5*m.base_depth + 10)
            .add(
                cq.Workplane('XY').rect(0.5*m.base_width, 5, forConstruction=True)
            )
            .add(
                cq.Workplane('XY').rect(5, 15, forConstruction=True).translate((0, 10))
            )
            .combine_wires()
            .toPending()
            .extrude(m.rib_thickness)
        )
        result_body = base.union(boss).union(rib)
        self.model = result_body

result = UniversalJointHousing(cq.Workplane('XY'), m).model
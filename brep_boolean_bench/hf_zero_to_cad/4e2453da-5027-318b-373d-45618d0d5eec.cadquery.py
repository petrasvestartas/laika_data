import cadquery as cq
from types import SimpleNamespace as Measures

class AntennaMastBase:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .rect(m.plate_width, m.plate_height)
            .extrude(m.plate_thickness)
            .edges("|Z")
            .chamfer(m.chamfer)
        )
        base = base.faces("<Z").workplane().hole(m.mast_hole_diameter)
        base = base.faces("<Z").workplane().hole(m.mast_insert_diameter, depth=m.mast_insert_depth)
        flange_left = (
            base.faces("<Y")
            .workplane(centerOption="CenterOfMass")
            .rect(m.flange_width, m.flange_length)
            .extrude(m.flange_thickness)
        )
        flange_right = (
            base.faces(">Y")
            .workplane(centerOption="CenterOfMass")
            .rect(m.flange_width, m.flange_length)
            .extrude(m.flange_thickness)
        )
        assembled = base.union(flange_left).union(flange_right)
        assembled = (
            assembled.faces(">Z")
            .workplane()
            .pushPoints([
                (-m.mount_offset_x,  m.flange_offset_y),
                ( m.mount_offset_x,  m.flange_offset_y),
                (-m.mount_offset_x, -m.flange_offset_y),
                ( m.mount_offset_x, -m.flange_offset_y)
            ])
            .hole(m.mount_hole_diameter)
        )
        self.model = assembled

measures = Measures(
    plate_width=80,
    plate_height=60,
    plate_thickness=10,
    chamfer=1,
    mast_hole_diameter=12,
    mast_insert_diameter=8,
    mast_insert_depth=20,
    flange_width=20,
    flange_length=30,
    flange_thickness=8,
    mount_hole_diameter=5,
    mount_offset_x=6,
    flange_offset_y=25
)

result = AntennaMastBase(cq.Workplane("XY"), measures).model
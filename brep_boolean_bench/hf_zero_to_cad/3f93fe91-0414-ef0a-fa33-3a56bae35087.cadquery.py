import cadquery as cq
from types import SimpleNamespace as Measures

total_width = 80.0
total_height = 100.0
plate_thickness = 8.0
rib_height = 4.0
rib_width = 8.0
rib_spacing = 12.0
chamfer_size = 1.0
mount_hole_diameter = 5.0
hub_hole_diameter = 12.0
hole_offset = 30.0

class HubHolder:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .rect(m.width, m.height)
            .extrude(m.thickness)
        )
        num_ribs = int((m.width - m.rib_spacing) // (m.rib_width + m.rib_spacing))
        rib_start_x = -m.width/2 + m.rib_spacing + m.rib_width/2
        ribs = cq.Workplane("XY")
        for i in range(num_ribs):
            x = rib_start_x + i * (m.rib_width + m.rib_spacing)
            ribs = ribs.union(
                cq.Workplane("XY")
                .center(x, 0)
                .rect(m.rib_width, m.height - 2*m.rib_spacing)
                .extrude(m.rib_height)
            )
        ribs = ribs.translate((0, 0, m.thickness))
        solid = base.union(ribs)
        hole_positions = [
            (-m.width/2 + m.hole_offset, -m.height/2 + m.hole_offset),
            ( m.width/2 - m.hole_offset, -m.height/2 + m.hole_offset),
            (-m.width/2 + m.hole_offset,  m.height/2 - m.hole_offset),
            ( m.width/2 - m.hole_offset,  m.height/2 - m.hole_offset),
        ]
        solid = (
            solid.faces(">Z")
            .workplane()
            .pushPoints(hole_positions)
            .hole(m.mount_hole_dia)
        )
        solid = (
            solid.faces(">Z")
            .workplane()
            .center(0, 0)
            .hole(m.hub_hole_dia)
        )
        solid = solid.edges("|Z").chamfer(m.chamfer)
        self.model = solid

measures = Measures(
    width=total_width,
    height=total_height,
    thickness=plate_thickness,
    rib_width=rib_width,
    rib_height=rib_height,
    rib_spacing=rib_spacing,
    chamfer=chamfer_size,
    mount_hole_dia=mount_hole_diameter,
    hub_hole_dia=hub_hole_diameter,
    hole_offset=hole_offset,
)

result = HubHolder(cq.Workplane("XY"), measures).model
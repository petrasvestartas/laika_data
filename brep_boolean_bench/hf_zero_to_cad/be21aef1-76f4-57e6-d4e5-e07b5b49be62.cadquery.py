import cadquery as cq
from types import SimpleNamespace as Measures

plate_width = 80.0
plate_depth = 60.0
plate_thickness = 5.0

socket_width = 30.0
socket_depth = 20.0
socket_height = 12.0
socket_chamfer = 1.5

rib_thickness = 3.0
rib_height = 40.0
rib_width = plate_width * 0.9

hole_diameter = 5.0
csk_diameter = 9.0
csk_angle = 90.0
hole_spacing_x = 30.0
hole_spacing_y = 20.0
hole_rows = 2
hole_cols = 2
hole_offset_x = -((hole_cols-1)*hole_spacing_x)/2
hole_offset_y = -((hole_rows-1)*hole_spacing_y)/2

class BracketWithXMount:
    def __init__(self, workplane, measures):
        self.workplane = workplane
        self.measures = measures
        self.build()
    def build(self):
        m = self.measures
        base = (
            cq.Workplane("XY")
            .box(m.plate_width, m.plate_depth, m.plate_thickness, centered=[True, True, False])
        )
        socket = (
            cq.Workplane("XY")
            .center(0, -m.plate_depth/2 + m.socket_depth/2)
            .rect(m.socket_width, m.socket_depth)
            .extrude(m.socket_height)
            .edges("<Y")
            .chamfer(m.socket_chamfer)
        )
        rib = (
            cq.Workplane("XY")
            .center(0, m.plate_depth/2 - m.rib_width/2)
            .box(m.rib_thickness, m.rib_width, m.rib_height, centered=[True, True, False])
        )
        bracket = base.union(rib)
        bracket = bracket.cut(socket)
        # Tapped holes on top face
        hole_positions = []
        for i in range(m.hole_rows):
            for j in range(m.hole_cols):
                x = m.hole_offset_x + j*m.hole_spacing_x
                y = m.hole_offset_y + i*m.hole_spacing_y
                hole_positions.append((x, y))
        bracket = (
            bracket.faces(">Z").workplane()
            .pushPoints(hole_positions)
            .cskHole(m.hole_diameter, m.csk_diameter, m.csk_angle)
        )
        self.model = bracket

measures = Measures(
    plate_width=plate_width,
    plate_depth=plate_depth,
    plate_thickness=plate_thickness,
    socket_width=socket_width,
    socket_depth=socket_depth,
    socket_height=socket_height,
    socket_chamfer=socket_chamfer,
    rib_thickness=rib_thickness,
    rib_height=rib_height,
    rib_width=rib_width,
    hole_diameter=hole_diameter,
    csk_diameter=csk_diameter,
    csk_angle=csk_angle,
    hole_spacing_x=hole_spacing_x,
    hole_spacing_y=hole_spacing_y,
    hole_rows=hole_rows,
    hole_cols=hole_cols,
    hole_offset_x=hole_offset_x,
    hole_offset_y=hole_offset_y,
)

result = BracketWithXMount(cq.Workplane("XY"), measures).model
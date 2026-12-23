import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    block_width=80.0,
    block_height=40.0,
    block_thickness=20.0,
    arc_radius=15.0,
    rib_width=30.0,
    rib_height=15.0,
    rib_depth=5.0,
    chamfer=2.0,
    hole_diameter=5.0,
    hole_rows=2,
    hole_columns=4,
    hole_spacing_x=15.0,
    hole_spacing_y=20.0,
    hole_offset_x=0.0,
    hole_offset_y=0.0,
)

m.hole_offset_x = - ( (m.hole_columns - 1) * m.hole_spacing_x ) / 2.0
m.hole_offset_y = - ( (m.hole_rows - 1) * m.hole_spacing_y ) / 2.0

base = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(m.block_width, 0)
    .lineTo(m.block_width, m.block_height)
    .lineTo(m.block_width/2.0, m.block_height + m.arc_radius)
    .threePointArc((0, m.block_height + m.arc_radius), (0, m.block_height))
    .close()
    .extrude(m.block_thickness)
)

rib = (
    base
    .faces("<Y")
    .workplane()
    .rect(m.rib_width, m.rib_height)
    .extrude(m.rib_depth)
)

# no chamfer
result = (
    rib
    .faces(">Z")
    .workplane()
    .center(m.hole_offset_x, m.hole_offset_y)
    .rarray(m.hole_spacing_x, m.hole_spacing_y, m.hole_columns, m.hole_rows)
    .hole(m.hole_diameter)
)

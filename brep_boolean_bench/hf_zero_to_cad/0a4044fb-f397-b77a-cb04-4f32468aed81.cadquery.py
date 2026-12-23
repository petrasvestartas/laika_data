import cadquery as cq
from types import SimpleNamespace as Measures

measures = Measures(
    base_width=80.0,
    base_depth=40.0,
    base_height=6.0,
    rib_width=30.0,
    rib_thickness=4.0,
    rib_height=10.0,
    hole_spacing_x=20.0,
    hole_spacing_y=15.0,
    hole_diameter=5.0,
    cbore_diameter=8.0,
    cbore_depth=3.0
)

m = measures

base = (
    cq.Workplane("XY")
    .box(m.base_width, m.base_depth, m.base_height)
    .translate((0, 0, m.base_height / 2))
)

rib = (
    cq.Workplane("XY")
    .workplane(offset=m.base_height)
    .center(0, 0)
    .rect(m.rib_width, m.rib_thickness)
    .extrude(m.rib_height)
    .faces(">Z")
    .workplane()
    .rect(m.rib_width - 4, m.rib_thickness - 2)
    .cutBlind(-m.rib_height)
)

combined = base.union(rib)

hole_positions = [
    (-m.hole_spacing_x / 2, -m.hole_spacing_y / 2),
    ( m.hole_spacing_x / 2, -m.hole_spacing_y / 2),
    (-m.hole_spacing_x / 2,  m.hole_spacing_y / 2),
    ( m.hole_spacing_x / 2,  m.hole_spacing_y / 2),
    (-m.hole_spacing_x, -m.hole_spacing_y),
    ( m.hole_spacing_x, -m.hole_spacing_y),
    (-m.hole_spacing_x,  m.hole_spacing_y),
    ( m.hole_spacing_x,  m.hole_spacing_y)
]

result = (
    combined
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
)

import cadquery as cq
from types import SimpleNamespace as Measures

measures = Measures(
    width=70.0,
    height=30.0,
    thickness=5.0,
    outer_radius=10.0,
    split_gap=2.0,
    rib_width=4.0,
    rib_height=8.0,
    rib_spacing=10.0,
    chamfer=1.0,
    bolt=Measures(
        x=20.0,
        y=5.0,
        diameter=4.0,
        cbore_diameter=6.0,
        cbore_depth=3.0
    )
)

m = measures

base = (
    cq.Workplane('XY')
    .moveTo(-m.width/2, 0)
    .lineTo(-m.width/2, m.height - m.outer_radius)
    .radiusArc((-m.width/2 + m.outer_radius, m.height), m.outer_radius)
    .lineTo(m.width/2 - m.outer_radius, m.height)
    .radiusArc((m.width/2, m.height - m.outer_radius), m.outer_radius)
    .lineTo(m.width/2, m.split_gap)
    .lineTo(-m.width/2, m.split_gap)
    .close()
    .extrude(m.thickness)
)

body = (
    base
    .faces('>Z')
    .workplane()
    .rect(m.width - 2*m.outer_radius, m.split_gap)
    .cutBlind(-m.thickness)
)

body = body.edges().chamfer(m.chamfer)

rib_count = int((m.width - 2*m.outer_radius) // (m.rib_width + m.rib_spacing))
if rib_count < 1:
    rib_count = 1
ribs = (
    cq.Workplane('XY')
    .workplane(offset=m.thickness)
    .rarray(m.rib_width + m.rib_spacing, 0, rib_count, 1, center=True)
    .rect(m.rib_width, m.rib_height)
    .extrude(m.thickness/2)
)

body = body.union(ribs)

body = (
    body
    .faces('>Z')
    .workplane()
    .center(m.bolt.x - m.width/2 + m.outer_radius, m.bolt.y)
    .cboreHole(m.bolt.diameter, m.bolt.cbore_diameter, m.bolt.cbore_depth)
)

result = body

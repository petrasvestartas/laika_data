import cadquery as cq
from math import asin, pi
from types import SimpleNamespace as Measures

m = Measures(
    linear_width=70.0,
    depth=20.0,
    height=12.0,
    arc_outer_diameter=100.0,
    slot_outer_width=12.0,
    slot_inner_width=6.0,
    chamfer_dist=0.8,
    countersink_diameter=8.0,
    countersink_angle=82.0,
    bolt_diameter=4.0,
)

m.arc_outer_radius = 0.5 * m.arc_outer_diameter
m.slot_depth = 0.6 * m.height  # blind slot depth

# Base rectangular block
base = (
    cq.Workplane('XY')
    .rect(m.linear_width, m.depth)
    .extrude(m.height)
)

# Cylinder to define curved outer surface (intersection)
curved = (
    cq.Workplane('XY')
    .center(0, -(m.arc_outer_radius - m.depth/2))
    .circle(m.arc_outer_radius)
    .extrude(m.height)
)

arc_block = (
    base
    .intersect(curved)
    .edges('|Z')
    .chamfer(m.chamfer_dist)
)

# Tapered blind slot along Y direction, centered in X
result = (
    arc_block
    .faces('>Z')
    .workplane()
    .polyline([
        (-m.slot_outer_width/2,  m.depth/2),
        ( m.slot_outer_width/2,  m.depth/2),
        ( m.slot_inner_width/2, -m.depth/2),
        (-m.slot_inner_width/2, -m.depth/2),
        (-m.slot_outer_width/2,  m.depth/2),
    ])
    .close()
    .cutBlind(-m.slot_depth)
    .faces('>Z')
    .workplane()
    .center(0, -m.depth/2)
    .cskHole(m.bolt_diameter, m.countersink_diameter, m.countersink_angle, depth=m.height - m.slot_depth)
)

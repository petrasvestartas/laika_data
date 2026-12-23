import cadquery as cq
from math import acos, degrees
from types import SimpleNamespace as Measures

m = Measures(
    linear_width = 55.0,
    depth = 12.0,
    height = 12.0,
    arc_outer_diameter = 90.0,
    vertical_chamfer = 0.8,
    top_chamfer = 1.0,
    slot_width = 6.0,
    slot_length = 30.0,
    slot_depth = 10.0,
    holes = Measures(
        hole_offset = 20.0,
        bolt_diameter = 4.0,
        head_diameter = 7.0,
        head_height = 3.0
    )
)

m.arc_outer_radius = 0.5 * m.arc_outer_diameter
m.arc_center_diameter = m.arc_outer_diameter - m.depth
m.arc_center_radius = 0.5 * m.arc_center_diameter
m.arc_center_angle = degrees(acos((2 * m.arc_center_radius**2 - m.linear_width**2) / (2 * m.arc_center_radius**2)))
m.arc_secant_angle = 0.5 * (180.0 - m.arc_center_angle)

path = (
    cq.Workplane('XY')
    .radiusArc((m.linear_width, 0.0), m.arc_center_radius)
    .wire()
)

base = (
    cq.Workplane('XY')
    .transformed(rotate=(90, -m.arc_secant_angle, 0))
    .rect(m.depth, m.height)
    .sweep(path, transition='round')
    .edges('|Z')
    .chamfer(m.vertical_chamfer)
    .edges('>Z')
    .chamfer(m.top_chamfer)
)

# Cross slot on top face
slot_cut = (
    base.faces('>Z').workplane()
    .rect(m.slot_width, m.slot_length)
    .cutBlind(-m.slot_depth)
    .workplane(offset=0)
    .rect(m.slot_length, m.slot_width)
    .cutBlind(-m.slot_depth)
)

# Countersunk holes symmetrical about centerline
holes = (
    slot_cut.faces('>Z').workplane()
    .center(m.holes.hole_offset, 0)
    .cboreHole(m.holes.bolt_diameter, m.holes.head_diameter, m.holes.head_height)
    .center(-m.holes.hole_offset, 0)
    .cboreHole(m.holes.bolt_diameter, m.holes.head_diameter, m.holes.head_height)
)

result = holes

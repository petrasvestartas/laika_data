import cadquery as cq
from math import acos, degrees, cos, pi
from types import SimpleNamespace as Measures

m = Measures(
    linear_width = 60.0,
    depth = 15.0,
    height = 12.0,
    arc_outer_diameter = 100.0,
    vertical_fillet = 2.0,
    top_fillet = 3.0,
    internal_fillet = 0.5,
    hex_across_flats = 10.0,
    pocket_depth = 4.0,
    pocket_offset_x = 0.0,
    pocket_offset_z = 0.0,
)

m.arc_outer_radius = 0.5 * m.arc_outer_diameter
m.arc_center_diameter = m.arc_outer_diameter - m.depth
m.arc_center_radius = 0.5 * m.arc_center_diameter
m.arc_center_angle = degrees(acos((2 * m.arc_center_radius**2 - m.linear_width**2) / (2 * m.arc_center_radius**2)))
m.arc_secant_angle = 0.5 * (180 - m.arc_center_angle)

path = (
    cq.Workplane("XY")
    .radiusArc((m.linear_width, 0.0), m.arc_center_radius)
    .wire()
)

block = (
    cq.Workplane("XY")
    .transformed(rotate = (90, -m.arc_secant_angle, 0))
    .rect(m.depth, m.height)
    .sweep(path, transition = "round")
    .edges("|Z").fillet(m.vertical_fillet)
    .edges(">Z").fillet(m.top_fillet)
)

hex_radius = m.hex_across_flats/(2*cos(pi/6))

result = (
    block.faces(">Z").workplane()
    .center(m.pocket_offset_x, m.pocket_offset_z)
    .polygon(6, hex_radius)
    .cutBlind(m.pocket_depth)
)

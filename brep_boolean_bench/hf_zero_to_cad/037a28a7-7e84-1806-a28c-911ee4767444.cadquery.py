import cadquery as cq
from math import acos, degrees

class Measures:
    def __init__(self, **kwargs):
        for k, v in kwargs.items():
            setattr(self, k, v)

m = Measures(
    linear_width=60.0,
    depth=12.0,
    height=10.0,
    arc_outer_diameter=80.0,
    vertical_fillet=2.0,
    top_fillet=1.5,
    chamfer_distance=0.8,
    boss_radius=7.0,
    boss_height=5.0,
    boss_offset_y=4.0,
    boss_offset_z=0.0,
    hole_diameter=4.0,
    head_diameter=8.0,
    head_height=3.0,
    hole_offset_y=5.0,
    hole_offset_z=0.0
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

base = (
    cq.Workplane("XY")
    .transformed(rotate=(90, -m.arc_secant_angle, 0))
    .rect(m.depth, m.height)
    .sweep(path, transition="round")
    .edges("|Z")
    .fillet(m.vertical_fillet)
    .edges(">Z")
    .fillet(m.top_fillet)
    .faces("<X")
    .chamfer(m.chamfer_distance)
)

with_boss = (
    base
    .faces("<X").workplane()
    .center(m.boss_offset_y, m.boss_offset_z)
    .circle(m.boss_radius)
    .extrude(-m.boss_height)
)

result = (
    with_boss
    .faces("<X").workplane()
    .center(m.hole_offset_y, m.hole_offset_z)
    .cboreHole(m.hole_diameter, m.head_diameter, m.head_height)
)

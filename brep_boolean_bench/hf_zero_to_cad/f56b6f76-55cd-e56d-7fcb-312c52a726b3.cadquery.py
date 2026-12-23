import cadquery as cq
from math import acos, degrees
from types import SimpleNamespace as Measures

m = Measures(
    linear_width = 60.0,
    depth = 12.0,
    height = 14.0,
    arc_outer_diameter = 100.0,
    fillet_radius = 2.0,
    slot_width = 15.0,
    slot_depth = 5.0,
    slot_recess_depth = 3.0,
    hole_diameter = 6.0,
    hole_depth = 10.0,
    chamfer = 0.8,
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

profile_points = [
    (-m.depth/2, -m.height/2),
    ( m.depth/2, -m.height/2),
    ( m.depth/2, -m.height/4),
    ( m.depth/2 + m.depth/4, 0),
    ( m.depth/2,  m.height/4),
    ( m.depth/2,  m.height/2),
    (-m.depth/2,  m.height/2)
]

result = (
    cq.Workplane("XY")
    .transformed(rotate=(90, -m.arc_secant_angle, 0))
    .polyline(profile_points)
    .close()
    .sweep(path, transition="round")
    .edges(">X")
    .fillet(m.fillet_radius)
    .edges("<Z")
    .chamfer(m.chamfer)
    .faces(">Z")
    .workplane()
    .center(0, -m.depth/4)
    .rect(m.slot_width, m.slot_depth)
    .cutBlind(m.slot_recess_depth)
    .faces("<X")
    .workplane()
    .center(m.linear_width/4, 0)
    .hole(m.hole_diameter, m.hole_depth)
)

import cadquery as cq
import math
from types import SimpleNamespace as Measures

m = Measures(
    linear_width = 60.0,
    block_depth = 12.0,
    block_height = 14.0,
    arc_outer_diameter = 100.0,
    shoulder_thickness = 6.0,
    shoulder_height = 4.0,
    top_fillet = 1.0,
    chamfer_distance = 0.8,
    hole_diameter = 4.0,
    hole_depth = 12.0,
    thread_pitch = 0.7,
)

m.arc_outer_radius = 0.5 * m.arc_outer_diameter
m.arc_center_diameter = m.arc_outer_diameter - m.block_depth
m.arc_center_radius = 0.5 * m.arc_center_diameter
m.arc_center_angle = math.degrees(
    math.acos(
        (2 * m.arc_center_radius ** 2 - m.linear_width ** 2) / (2 * m.arc_center_radius ** 2)
    )
)
m.arc_secant_angle = 0.5 * (180 - m.arc_center_angle)

path = (
    cq.Workplane("XY")
    .radiusArc((m.linear_width, 0.0), m.arc_center_radius)
    .wire()
)

result = (
    cq.Workplane("XY")
    .transformed(rotate=(90, -m.arc_secant_angle, 0))
    .polyline([
        (0, 0),
        (m.block_depth, 0),
        (m.block_depth, m.block_height - m.shoulder_height),
        (m.block_depth - m.shoulder_thickness, m.block_height - m.shoulder_height),
        (m.block_depth - m.shoulder_thickness, m.block_height),
        (0, m.block_height),
        (0, 0)
    ])
    .close()
    .wire()
    .sweep(path, transition="round")
    .edges()
    .chamfer(m.chamfer_distance)
    .edges(">Z")
    .fillet(m.top_fillet)
    .workplane()
    .center(m.arc_outer_radius - m.block_depth / 2, 0)
    .hole(m.hole_diameter, m.hole_depth)
)

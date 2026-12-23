import cadquery as cq
import math
from types import SimpleNamespace as Measures

m = Measures(
    linear_width=70.0,
    depth=15.0,
    height=20.0,
    arc_outer_diameter=100.0,
    vertical_fillet=2.0,
    top_chamfer=1.0,
    scallop_radius=3.0,
    scallop_depth=4.0,
    relief_width=30.0,
    relief_height=10.0,
    relief_depth=5.0,
    through_hole_diameter=5.0,
    step_height=5.0,
    step_depth=3.0
)

m.arc_outer_radius = 0.5 * m.arc_outer_diameter
m.arc_inner_radius = m.arc_outer_radius - m.depth
m.arc_center_angle = math.degrees(math.acos((2 * m.arc_inner_radius**2 - m.linear_width**2) / (2 * m.arc_inner_radius**2)))
m.arc_secant_angle = 0.5 * (180.0 - m.arc_center_angle)

# Sweep base rectangular profile along arc
path = (
    cq.Workplane("XY")
    .radiusArc((m.linear_width, 0), m.arc_inner_radius)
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
    .chamfer(m.top_chamfer)
)

# Add stepped feature by cutting a rectangular pocket on the bottom face
stepped = (
    base
    .faces("<Z")
    .workplane()
    .center(0, -m.height/2 + m.step_height/2)
    .rect(m.depth, m.step_height)
    .cutBlind(m.step_depth)
)

# Scalloped edge – circular pockets on top face
num_sc = max(int(m.linear_width // (2 * m.scallop_radius)), 1)
scallop_spacing = m.linear_width / (num_sc + 1)
scalloped = (
    stepped
    .faces(">Z")
    .workplane()
    .rarray(scallop_spacing, 0, num_sc, 1)
    .circle(m.scallop_radius)
    .cutBlind(m.scallop_depth)
)

# Relief cut on inner side face (<X)
relief = (
    scalloped
    .faces("<X")
    .workplane()
    .center(-m.linear_width/4, 0)
    .rect(m.relief_width, m.relief_height)
    .cutBlind(m.relief_depth)
)

# Central through hole
result = (
    relief
    .faces(">Z")
    .workplane()
    .hole(m.through_hole_diameter)
)

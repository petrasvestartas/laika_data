import cadquery as cq
from math import acos, degrees

# Parameters
block_linear_width = 60.0
block_depth = 12.0
block_height = 12.0
arc_outer_diameter = 90.0
outer_fillet_radius = 2.0
hole_diameter = 4.0
hole_pattern_radius = 25.0
hole_count = 8
boss_diameter = 15.0
boss_pocket_depth = 6.0
boss_protrusion_height = 3.0

# Derived measures
arc_outer_radius = 0.5 * arc_outer_diameter
arc_center_diameter = arc_outer_diameter - block_depth
arc_center_radius = 0.5 * arc_center_diameter
arc_center_angle = degrees(acos((2 * arc_center_radius**2 - block_linear_width**2) / (2 * arc_center_radius**2)))
arc_secant_angle = 0.5 * (180 - arc_center_angle)

# Path for sweep (arc)
path = (
    cq.Workplane("XY")
    .radiusArc((block_linear_width, 0.0), arc_center_radius)
    .wire()
)

# Base block via sweep of rectangular profile
base = (
    cq.Workplane("XY")
    .transformed(rotate=(90, -arc_secant_angle, 0))
    .rect(block_depth, block_height)
    .sweep(path, transition="round")
    .edges("|Z")
    .fillet(outer_fillet_radius)
)

# Add circular pattern of holes on top face
top_with_holes = (
    base.faces(">Z").workplane()
    .polarArray(count=hole_count, startAngle=0, angle=360, radius=hole_pattern_radius)
    .hole(hole_diameter)
)

# Create recessed boss at center
# Cut pocket
with_pocket = (
    top_with_holes.faces(">Z").workplane()
    .center(0, 0)
    .circle(boss_diameter / 2)
    .cutBlind(boss_pocket_depth)
)
# Add boss protrusion inside pocket (does not reach top surface)
result = (
    with_pocket.faces("<Z").workplane(offset=-boss_pocket_depth)
    .center(0, 0)
    .circle(boss_diameter / 2)
    .extrude(boss_protrusion_height)
)

import cadquery as cq
import math as m

# Parameters
arm_length = 60.0
leg_length = 40.0
bar_thickness = 10.0
bracket_depth = 12.0
rib_height = 8.0
rib_thickness = 4.0
rib_offset = 2.0
hole_diameter = 6.0
countersink_angle = 82.0
chamfer_size = 1.0

# Vertical leg solid
vertical_leg = (
    cq.Workplane("XY")
    .rect(bar_thickness, leg_length)
    .translate((bar_thickness/2, leg_length/2, 0))
    .extrude(bracket_depth)
)

# Horizontal arm solid
horizontal_arm = (
    cq.Workplane("XY")
    .rect(arm_length, bar_thickness)
    .translate((arm_length/2, bar_thickness/2, 0))
    .extrude(bracket_depth)
)

# Base L‑shaped bracket (union of legs)
base_bracket = vertical_leg.union(horizontal_arm)

# Reinforcing rib (right‑angled triangular) sketch and extrusion
rib_profile = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (rib_thickness, 0),
        (0, rib_height)
    ])
    .close()
    .translate((rib_offset, rib_offset, 0))
    .extrude(bracket_depth)
)

# Combine rib with base
bracket_with_rib = base_bracket.union(rib_profile)

# Countersunk hole location on horizontal arm (relative to inner corner)
hole_center_x = bar_thickness / 2
hole_center_y = arm_length - 15.0

# Apply countersunk hole
bracket_hole = (
    bracket_with_rib
    .faces(">Z")
    .workplane()
    .center(hole_center_x, hole_center_y)
    .cskHole(hole_diameter, bracket_depth, countersink_angle)
)

# Apply chamfer to all outer edges for safety
result = (
    bracket_hole
    .edges()
    .chamfer(chamfer_size)
)

import cadquery as cq
import math
# Parameters
num_teeth = 28
module = 2.0
gear_thickness = 10.0
set_screw_diameter = 3.0
set_screw_head_diameter = 6.0
set_screw_head_depth = 2.0
set_screw_head_angle = 90.0
boss_radius = 6.0
boss_extra_height = 2.0
fillet_radius = 0.5
chamfer_distance = 0.5
# Derived dimensions
pitch_diameter = module * num_teeth
pitch_radius = pitch_diameter / 2.0
addendum = module
dedendum = 1.25 * module
addendum_radius = pitch_radius + addendum
dedendum_radius = pitch_radius - dedendum
circular_pitch = math.pi * module
tooth_thickness = circular_pitch / 2.0
angular_tooth = tooth_thickness / pitch_radius
half_angle = angular_tooth / 2.0
# Base blank
blank = cq.Workplane("XY").circle(dedendum_radius).extrude(gear_thickness)
# Tooth profile points
points = [
    (dedendum_radius * math.cos(-half_angle), dedendum_radius * math.sin(-half_angle)),
    (addendum_radius * math.cos(-half_angle), addendum_radius * math.sin(-half_angle)),
    (addendum_radius * math.cos(half_angle), addendum_radius * math.sin(half_angle)),
    (dedendum_radius * math.cos(half_angle), dedendum_radius * math.sin(half_angle)),
]
# One tooth solid
one_tooth = cq.Workplane("XY").polyline(points).close().extrude(gear_thickness)
# Create gear by rotating and unioning teeth
gear_body = blank
for i in range(num_teeth):
    angle = i * 360.0 / num_teeth
    gear_body = gear_body.union(one_tooth.rotate((0,0,0), (0,0,1), angle))
# Central boss
boss = cq.Workplane("XY").circle(boss_radius).extrude(gear_thickness + boss_extra_height)
gear_with_boss = gear_body.union(boss)
# Set screw hole with countersink, fillet, chamfer
result = (
    gear_with_boss
    .faces("<Z")
    .workplane()
    .hole(set_screw_diameter)
    .cskHole(set_screw_head_diameter, set_screw_head_depth, set_screw_head_angle)
    .edges("|Z")
    .fillet(fillet_radius)
    .edges(">Z")
    .chamfer(chamfer_distance)
)

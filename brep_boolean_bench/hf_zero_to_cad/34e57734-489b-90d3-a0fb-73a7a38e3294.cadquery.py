import cadquery as cq
import math

num_teeth = 22
module = 2.0
pressure_angle_deg = 20.0
helix_angle_deg = 15.0
gear_thickness = 10.0
boss_fraction = 0.4
keyway_width = 4.0
keyway_depth = 8.0
root_fillet = 0.5

pitch_diameter = module * num_teeth
pitch_radius = pitch_diameter / 2.0
addendum = module
dedendum = 1.25 * module
outer_radius = pitch_radius + addendum
root_radius = pitch_radius - dedendum

points = []
step = math.tau / (num_teeth * 2)  # tau = 2*pi
for i in range(num_teeth * 2):
    angle = i * step
    radius = outer_radius if i % 2 == 0 else root_radius
    x = radius * math.cos(angle)
    y = radius * math.sin(angle)
    points.append((x, y))

gear_profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

helix_angle_rad = math.radians(helix_angle_deg)
turns = (gear_thickness * math.tan(helix_angle_rad)) / pitch_diameter
twist_angle = turns * 360.0

gear_body = gear_profile.twistExtrude(gear_thickness, twist_angle)

boss_radius = root_radius * boss_fraction
boss = cq.Workplane("XY").circle(boss_radius).extrude(gear_thickness)

keyway = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(keyway_width, keyway_depth)
    .extrude(gear_thickness + 2)
)

result = (
    gear_body.union(boss)
    .cut(keyway)
    .edges("|Z")
    .fillet(root_fillet)
)

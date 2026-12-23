import cadquery as cq
import math

gear_height = 30.0
cone_angle_deg = 45.0
num_teeth = 12
hub_radius = 8.0
hub_thickness = 12.0
hub_chamfer = 0.5
keyway_width = 2.0
keyway_depth = hub_radius - hub_chamfer
keyway_length = hub_thickness
tooth_depth = 4.0
tooth_space_angle = 360.0 / (num_teeth * 2)
chamfer_dist = 0.3

base_radius = gear_height * math.tan(math.radians(cone_angle_deg))
inner_radius = hub_radius + 2.0
outer_radius = base_radius - tooth_depth
half_angle = math.radians(tooth_space_angle / 2)

cone_solid = cq.Solid.makeCone(gear_height, 0, base_radius)
cone = cq.Workplane("XY").add(cone_solid)

hub = (
    cq.Workplane("XY")
    .cylinder(hub_thickness, hub_radius)
    .translate((0, 0, gear_height + hub_thickness / 2))
    .edges()
    .chamfer(hub_chamfer)
)

spine_radius = hub_radius - 1.0
spine = (
    cq.Workplane("XY")
    .cylinder(gear_height + hub_thickness, spine_radius)
    .translate((0, 0, (gear_height + hub_thickness) / 2))
)

gear = cone.union(hub).union(spine)

keyway = (
    cq.Workplane("XY")
    .box(keyway_width, keyway_depth, hub_thickness)
    .translate((hub_radius - keyway_width / 2, 0, gear_height + hub_thickness / 2))
)

gear = gear.cut(keyway)

points = [
    (inner_radius * math.cos(-half_angle), inner_radius * math.sin(-half_angle)),
    (outer_radius, 0),
    (inner_radius * math.cos(half_angle), inner_radius * math.sin(half_angle)),
]

tooth_cut_height = gear_height * 0.6
z_offset = gear_height * 0.2

tooth_gap = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(tooth_cut_height)
    .translate((0, 0, z_offset))
    .edges()
    .chamfer(chamfer_dist)
)

for i in range(num_teeth):
    angle = i * 360.0 / num_teeth
    rotated_gap = tooth_gap.rotate((0, 0, 0), (0, 0, 1), angle)
    gear = gear.cut(rotated_gap)

result = gear
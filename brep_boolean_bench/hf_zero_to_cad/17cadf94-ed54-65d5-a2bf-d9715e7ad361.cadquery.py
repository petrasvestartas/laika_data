import cadquery as cq
import math

num_teeth = 22
module = 4.0
gear_thickness = 10.0
addendum = module
dedendum = 1.25 * module
pitch_diameter = module * num_teeth
outer_radius = pitch_diameter / 2.0 + addendum
root_radius = pitch_diameter / 2.0 - dedendum
tooth_thickness = (3.141592653589793 * module) / 2.0
tooth_height = addendum
shaft_diameter = 10.0
keyway_width = 6.0
radial_len = outer_radius - root_radius
chamfer_size = 1.0
mount_hole_dia = 5.0
mount_radius = outer_radius - 5.0
pocket_radius = root_radius * 0.4
pocket_depth = gear_thickness * 0.5

base = cq.Workplane("XY").circle(root_radius).extrude(gear_thickness)

tooth = (
    cq.Workplane("XY")
    .rect(tooth_thickness, tooth_height)
    .translate((root_radius + tooth_height / 2.0, 0))
    .extrude(gear_thickness)
)

temp_gear = base
angle_step = 360.0 / num_teeth
for i in range(num_teeth):
    temp_gear = temp_gear.union(tooth.rotate((0, 0, 0), (0, 0, 1), i * angle_step))

gear = temp_gear
gear = gear.faces(">Z").workplane().hole(shaft_diameter)

keyway = (
    cq.Workplane("XY")
    .box(radial_len, keyway_width, gear_thickness)
    .translate((root_radius + radial_len / 2.0, 0, 0))
)
gear = gear.cut(keyway)

pocket = cq.Workplane("XY").circle(pocket_radius).extrude(pocket_depth)
gear = gear.cut(pocket)

for angle in (0, 90, 180, 270):
    x = mount_radius * math.cos(math.radians(angle))
    y = mount_radius * math.sin(math.radians(angle))
    hole_cyl = cq.Workplane("XY").circle(mount_hole_dia / 2.0).extrude(gear_thickness)
    hole_cyl = hole_cyl.translate((x, y, 0))
    gear = gear.cut(hole_cyl)

gear = gear.faces("-Z").edges().chamfer(chamfer_size)

result = gear
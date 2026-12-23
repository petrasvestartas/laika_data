import cadquery as cq
import math

module = 2.0
num_teeth = 20
pressure_angle = 20.0
thickness = 15.0
bore_dia = 10.0
addendum = module
dedendum = 1.25 * module
pitch_radius = (module * num_teeth) / 2.0
outer_radius = pitch_radius + addendum
root_radius = pitch_radius - dedendum
fillet_radius = 1.0
boss_width = 30.0
boss_length = 20.0
boss_height = 6.0
boss_hole_dia = 5.0
boss_hole_offset = 5.0
key_width = 5.0

half_tooth_angle = math.pi / num_teeth
x0 = root_radius * math.cos(-half_tooth_angle)
y0 = root_radius * math.sin(-half_tooth_angle)
x1 = outer_radius * math.cos(-half_tooth_angle)
y1 = outer_radius * math.sin(-half_tooth_angle)
x2 = outer_radius * math.cos(half_tooth_angle)
y2 = outer_radius * math.sin(half_tooth_angle)
x3 = root_radius * math.cos(half_tooth_angle)
y3 = root_radius * math.sin(half_tooth_angle)

base_disc = (
    cq.Workplane("XY")
    .circle(root_radius)
    .extrude(thickness)
)

tooth = (
    cq.Workplane("XY")
    .moveTo(x0, y0)
    .lineTo(x1, y1)
    .lineTo(x2, y2)
    .lineTo(x3, y3)
    .close()
    .extrude(thickness)
)

teeth = None
for i in range(num_teeth):
    angle = i * 360.0 / num_teeth
    rotated = tooth.rotate((0, 0, 0), (0, 0, 1), angle)
    teeth = rotated if teeth is None else teeth.union(rotated)

gear_body = base_disc.union(teeth)

gear_body = gear_body.edges("|Z").fillet(fillet_radius)

boss = (
    cq.Workplane("XY")
    .rect(boss_width, boss_length)
    .extrude(boss_height)
    .translate((0, 0, thickness))
)

gear_with_boss = gear_body.union(boss)

gear_with_boss = gear_with_boss.faces(">Z").workplane().hole(bore_dia)

hole_positions = [
    (-boss_width/2 + boss_hole_offset, -boss_length/2 + boss_hole_offset),
    ( boss_width/2 - boss_hole_offset, -boss_length/2 + boss_hole_offset),
    (-boss_width/2 + boss_hole_offset,  boss_length/2 - boss_hole_offset),
    ( boss_width/2 - boss_hole_offset,  boss_length/2 - boss_hole_offset),
]

gear_with_boss = (
    gear_with_boss
    .faces(">Z").workplane()
    .pushPoints(hole_positions)
    .hole(boss_hole_dia)
)

keyway = (
    cq.Workplane("XY")
    .rect(key_width, thickness*2)
    .extrude(thickness)
)

gear_with_boss = gear_with_boss.cut(keyway)

result = gear_with_boss
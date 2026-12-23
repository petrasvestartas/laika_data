import cadquery as cq
import math

base_outer_radius = 40.0
base_inner_radius = 25.0
gear_height = 12.0
outer_taper_angle = 10.0
central_hole_diameter = 8.0
tooth_count = 22
tooth_depth = 6.0
tooth_width_factor = 0.6
chamfer_size = 0.8
boss_width = 8.0
boss_depth = 4.0
boss_height = 3.0

outer = cq.Workplane("XY").circle(base_outer_radius).extrude(gear_height, taper=outer_taper_angle)
inner = cq.Workplane("XY").circle(base_inner_radius).extrude(gear_height)
base = outer.cut(inner).faces(">Z").workplane().hole(central_hole_diameter)

boss = (
    cq.Workplane("XY")
    .workplane(offset=gear_height)
    .center(base_outer_radius - boss_width/2, 0)
    .rect(boss_width, boss_depth)
    .extrude(boss_height)
)

base = base.union(boss).edges("|Z").chamfer(chamfer_size)

pitch_circumference = 2 * math.pi * base_outer_radius
tooth_pitch = pitch_circumference / tooth_count
tooth_width = tooth_pitch * tooth_width_factor

angle_step = 360.0 / tooth_count
geared = base
for i in range(tooth_count):
    tooth = (
        cq.Workplane("XY")
        .workplane(offset=gear_height)
        .center(tooth_depth/2, 0)
        .rect(tooth_width, tooth_depth)
        .extrude(-gear_height - 2)
        .translate((base_outer_radius, 0, 0))
        .rotate((0, 0, 0), (0, 0, 1), i * angle_step)
    )
    geared = geared.cut(tooth)

result = geared

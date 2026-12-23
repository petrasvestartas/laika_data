import cadquery as cq
import math
arm_length = 80
step1_len = 30
step2_len = 30
step3_len = 20
radius_base = 15
radius_step = 25
radius_tip = 10
total_length = arm_length
mid_z = step1_len + step2_len/2
hole_diameter = 10
hole_radius = hole_diameter/2
csk_diameter = 15
csk_radius = csk_diameter/2
csk_depth = 5
chamfer_dist = 1
arm = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(radius_base, 0)
    .lineTo(radius_base, step1_len)
    .lineTo(radius_step, step1_len)
    .lineTo(radius_step, step1_len + step2_len)
    .lineTo(radius_tip, step1_len + step2_len)
    .lineTo(radius_tip, total_length)
    .lineTo(0, total_length)
    .close()
    .revolve()
)
arm = arm.edges("(>Y and <Z)").chamfer(chamfer_dist)
for angle in [0, 90, 180, 270]:
    hole_cyl = (
        cq.Workplane("XZ")
        .circle(hole_radius)
        .extrude(total_length * 1.2)
        .translate((radius_step, 0, mid_z))
        .rotate((0, 0, 0), (0, 1, 0), angle)
    )
    csk = (
        cq.Solid.makeCone(csk_radius, hole_radius, csk_depth)
        .translate((radius_step, 0, mid_z - csk_depth/2))
        .rotate((0, 0, 0), (0, 1, 0), angle)
    )
    tool = hole_cyl.union(csk)
    arm = arm.cut(tool)
rib_thickness = 3
rib_height = radius_base - rib_thickness/2
rib = (
    cq.Workplane("XY")
    .rect(rib_thickness, total_length)
    .extrude(rib_height)
    .translate((rib_height/2, 0, total_length/2))
)
arm = arm.union(rib)
boss_radius = 12
boss_height = 10
boss = (
    cq.Workplane("XY")
    .circle(boss_radius)
    .extrude(boss_height)
    .translate((0, 0, -boss_height))
)
result = arm.union(boss)
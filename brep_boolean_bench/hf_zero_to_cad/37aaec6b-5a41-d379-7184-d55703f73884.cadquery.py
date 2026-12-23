import cadquery as cq
import math
bellows_length = 80.0
inner_radius = 12.0
wall_thickness = 3.0
outer_radius = inner_radius + wall_thickness
rib_count = 12
slot_width = 2.0
slot_depth = wall_thickness * 0.6
mount_hole_radius = 2.0
mount_hole_count = 4
chamfer_distance = 0.5
shell = cq.Workplane("XY").circle(outer_radius).extrude(bellows_length).shell(-wall_thickness)
result = shell
angle_step = 360.0 / rib_count
for i in range(rib_count):
    angle = i * angle_step
    slot = (
        cq.Workplane("XY")
        .box(slot_width, slot_depth, bellows_length)
        .translate((outer_radius - slot_depth / 2.0, 0, 0))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    result = result.cut(slot)
mount_radius = outer_radius - wall_thickness / 2.0
mount_angle_step = 360.0 / mount_hole_count
for i in range(mount_hole_count):
    angle = i * mount_angle_step
    hole = (
        cq.Workplane("XY")
        .circle(mount_hole_radius)
        .extrude(bellows_length)
        .translate((mount_radius, 0, 0))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    result = result.cut(hole)
result = result.edges("|Z").chamfer(chamfer_distance)

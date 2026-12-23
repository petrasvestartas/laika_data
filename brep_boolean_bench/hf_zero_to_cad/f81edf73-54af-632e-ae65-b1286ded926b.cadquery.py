import cadquery as cq
import math

plate_length = 80.0
plate_width = 60.0
plate_thickness = 8.0
boss_size = 20.0
boss_height = 10.0
ring_radius = 30.0
star_outer_radius = 5.0
star_inner_radius = 3.0
star_points = 5
star_count = 12
chamfer_distance = 0.5
mount_hole_diameter = 4.0
mount_hole_offset = 15.0

def star_profile(outer, inner, points):
    step = 360.0 / (points * 2)
    angle = 0.0
    pts = []
    for i in range(points * 2):
        r = outer if i % 2 == 0 else inner
        rad = math.radians(angle)
        pts.append((r * math.cos(rad), r * math.sin(rad)))
        angle += step
    return pts

star_shape = star_profile(star_outer_radius, star_inner_radius, star_points)

result = (
    cq.Workplane("XY")
    .box(plate_length, plate_width, plate_thickness)
    .faces("+Z")
    .workplane()
    .rect(boss_size, boss_size)
    .extrude(boss_height)
    .edges("|Z")
    .chamfer(chamfer_distance)
    .workplane(offset=plate_thickness)
    .polarArray(count=star_count, radius=ring_radius, startAngle=0, angle=360.0)
    .polyline(star_shape)
    .close()
    .cutBlind(- (plate_thickness + boss_height + 1))
    .workplane(offset=plate_thickness)
    .pushPoints([(-mount_hole_offset, -mount_hole_offset), (mount_hole_offset, -mount_hole_offset), (-mount_hole_offset, mount_hole_offset), (mount_hole_offset, mount_hole_offset)])
    .hole(mount_hole_diameter)
)

import cadquery as cq
import math

# Parameters
gear_length = 60.0
gear_outer_radius = 20.0
shaft_radius = 8.0
knurl_height = 4.0
knurl_width = 2.0
knurl_depth = 0.8
knurl_count = 24
thread_count = 33
thread_profile_base = 2.0
thread_profile_height = 2.0
chamfer_dist = 0.5

# Base gear cylinder
gear_body = cq.Workplane("XY").cylinder(gear_length, gear_outer_radius)
# Chamfer the outer top rim edge for safety
gear_body = gear_body.faces(">Z").edges().chamfer(chamfer_dist)

# Central shaft bore (to later add knurl)
gear_body = gear_body.cut(
    cq.Workplane("XY").cylinder(gear_length, shaft_radius)
)

# Thread cut profile (triangular)
thread_profile = (
    cq.Workplane("XY")
    .center(gear_outer_radius - thread_profile_height, 0)
    .polyline([
        (0, 0),
        (thread_profile_base/2, thread_profile_height),
        (-thread_profile_base/2, thread_profile_height),
        (0, 0)
    ])
    .close()
)

thread_cut = (
    thread_profile
    .twistExtrude(gear_length, 360*thread_count, combine=False)
)

gear_body = gear_body.cut(thread_cut)

# Knurl ridges on shaft
knurl = cq.Workplane("XY")
angle_step = 360.0 / knurl_count
for i in range(knurl_count):
    angle = i * angle_step
    rad = shaft_radius + knurl_depth/2
    x = rad * math.cos(math.radians(angle))
    y = rad * math.sin(math.radians(angle))
    ridge = (
        cq.Workplane("XY")
        .center(x, y)
        .transformed(rotate=cq.Vector(0,0,angle))
        .box(knurl_width, knurl_depth, knurl_height, centered=(True, True, False))
    )
    knurl = knurl.union(ridge)

# Shaft cylinder to hold knurl
shaft = cq.Workplane("XY").cylinder(gear_length, shaft_radius)
shaft = shaft.union(knurl)

# Combine shaft with gear body
result = gear_body.union(shaft)

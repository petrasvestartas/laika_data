import cadquery as cq
import math

num_teeth = 33
module = 2.5
thickness = 8.0
central_hole_d = 10.0
keyway_width = 5.0
keyway_depth = 8.0

pitch_radius = module * num_teeth / 2.0
outer_radius = pitch_radius + module
root_radius = pitch_radius - 1.25 * module
angular_pitch = 2 * math.pi / num_teeth
half_tooth = angular_pitch / 2.0

def polar_to_cart(r, theta):
    return (r * math.cos(theta), r * math.sin(theta))

root_start = polar_to_cart(root_radius, -half_tooth * 0.8)
outer_start = polar_to_cart(outer_radius, -half_tooth * 0.4)
outer_end = polar_to_cart(outer_radius, half_tooth * 0.4)
root_end = polar_to_cart(root_radius, half_tooth * 0.8)
one_tooth_pts = [root_start, outer_start, outer_end, root_end]

points = []
for i in range(num_teeth):
    angle = i * angular_pitch
    ca = math.cos(angle)
    sa = math.sin(angle)
    for (x, y) in one_tooth_pts:
        xr = x * ca - y * sa
        yr = x * sa + y * ca
        points.append((xr, yr))

gear_body = (
    cq.Workplane('XY')
    .polyline(points)
    .close()
    .extrude(thickness)
)
gear_body = gear_body.faces('>Z').workplane().hole(central_hole_d)
keyway = (
    cq.Workplane('XY')
    .center(outer_radius - keyway_depth/2.0, 0)
    .rect(keyway_depth, keyway_width)
    .extrude(thickness)
)
gear_body = gear_body.cut(keyway)
result = gear_body
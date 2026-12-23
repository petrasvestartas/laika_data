import cadquery as cq
from math import sin, cos, pi, floor

def hypocycloid(t, r1, r2):
    return ((r1 - r2) * cos(t) + r2 * cos(r1 / r2 * t - t),
            (r1 - r2) * sin(t) + r2 * sin(-(r1 / r2 * t - t)))

def epicycloid(t, r1, r2):
    return ((r1 + r2) * cos(t) - r2 * cos(r1 / r2 * t + t),
            (r1 + r2) * sin(t) - r2 * sin(r1 / r2 * t + t))

def gear_curve(t, r1=6, r2=1):
    if (-1) ** (1 + floor(t / (2 * pi) * (r1 / r2))) < 0:
        return epicycloid(t, r1, r2)
    else:
        return hypocycloid(t, r1, r2)

half_height = 5.0
total_height = half_height * 2
helix_twist = 15.0
spline_points = 6
spline_outer_radius = 8.0

half_gear = (
    cq.Workplane('XY')
    .parametricCurve(lambda t: gear_curve(t * 2 * pi, 6, 1))
    .twistExtrude(half_height, helix_twist)
)
mirrored_half = half_gear.mirror(mirrorPlane='XZ')
gear_body = half_gear.union(mirrored_half)
star_cut = (
    cq.Workplane('XY')
    .polygon(spline_points, spline_outer_radius)
    .extrude(total_height + 2)
)
result = gear_body.cut(star_cut)

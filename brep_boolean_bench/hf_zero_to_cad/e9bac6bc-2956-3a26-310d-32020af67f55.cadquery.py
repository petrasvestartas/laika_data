import cadquery as cq
from math import sin, cos, pi, floor

# Cycloidal gear curve functions

def hypocycloid(t, r1, r2):
    return (
        (r1 - r2) * cos(t) + r2 * cos(r1 / r2 * t - t),
        (r1 - r2) * sin(t) + r2 * sin(-(r1 / r2 * t - t))
    )

def epicycloid(t, r1, r2):
    return (
        (r1 + r2) * cos(t) - r2 * cos(r1 / r2 * t + t),
        (r1 + r2) * sin(t) - r2 * sin(r1 / r2 * t + t)
    )

def gear_curve(t, r1=30, r2=5):
    if (-1) ** (1 + floor(t / (2 * pi) * (r1 / r2))) < 0:
        return epicycloid(t, r1, r2)
    else:
        return hypocycloid(t, r1, r2)

# Primary dimensions (scaled to max 100 units)
gear_base_radius = 30
gear_thickness = 10
num_teeth = 20
tooth_depth = 5
tooth_width = (2 * pi * gear_base_radius) / num_teeth * 0.6
side_cut_width = 15
side_cut_height = 8
side_cut_depth = 6
chamfer_distance = 0.8

# Base gear solid using parametric cycloidal curve
base_gear = (
    cq.Workplane("XY")
    .parametricCurve(lambda t: gear_curve(t * 2 * pi, gear_base_radius, 5))
    .extrude(gear_thickness)
)

# Side cutout defined as a rectangular prism intersecting the gear
side_cut_box = (
    cq.Workplane("XY")
    .box(side_cut_depth, side_cut_height, gear_thickness)
    .translate((gear_base_radius - side_cut_depth / 2, 0, gear_thickness / 2))
)

gear_with_cut = base_gear.cut(side_cut_box)

# Tooth profile sketch rotated around Z to create full gear teeth
teeth = (
    cq.Workplane("XY")
    .moveTo(gear_base_radius, -tooth_width / 2)
    .lineTo(gear_base_radius + tooth_depth, 0)
    .lineTo(gear_base_radius, tooth_width / 2)
    .close()
    .polarArray(radius=0, startAngle=0, angle=360, count=num_teeth, rotate=True)
    .extrude(gear_thickness)
)

# Combine gear, side cut, and teeth, then apply a small chamfer to all edges
result = gear_with_cut.union(teeth).edges().chamfer(chamfer_distance)

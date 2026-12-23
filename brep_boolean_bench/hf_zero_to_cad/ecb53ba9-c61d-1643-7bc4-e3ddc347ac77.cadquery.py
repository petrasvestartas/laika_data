import math
import cadquery as cq

# Parameters
module = 2.0
num_teeth = 30
gear_width = 10.0
bevel_depth = 0.5
hole_radius = 4.0
step1_radius = 10.0
step1_length = 4.0
step2_radius = 7.0
step2_length = 3.0

tooth_thickness_ratio = 0.5

pitch_dia = module * num_teeth
outer_radius = pitch_dia / 2 + module
root_radius = pitch_dia / 2 - 1.25 * module

# Base gear body (cylinder up to root radius)
gear_body = (
    cq.Workplane("XY")
    .circle(root_radius)
    .extrude(gear_width)
)

# Central through hole
gear_body = gear_body.cut(
    cq.Workplane("XY").circle(hole_radius).extrude(gear_width)
)

# Create a single tooth space wedge for cutting
space_angle = 360.0 / num_teeth * (1 - tooth_thickness_ratio)
half_space = math.radians(space_angle / 2)
space_pts = [
    (0, 0),
    (outer_radius * math.cos(-half_space), outer_radius * math.sin(-half_space)),
    (outer_radius * math.cos(half_space), outer_radius * math.sin(half_space)),
]
wedge = (
    cq.Workplane("XY")
    .polyline(space_pts)
    .close()
    .extrude(gear_width)
)

# Cut tooth spaces around the gear
for i in range(num_teeth):
    angle = i * 360.0 / num_teeth
    gear_body = gear_body.cut(
        wedge.rotate((0, 0, 0), (0, 0, 1), angle)
    )

# Create bevel wedge to chamfer tooth tip
tooth_angle = 360.0 / num_teeth * tooth_thickness_ratio
half_tooth = math.radians(tooth_angle / 2)
bevel_pts = [
    (0, 0),
    ((outer_radius - bevel_depth) * math.cos(-half_tooth), (outer_radius - bevel_depth) * math.sin(-half_tooth)),
    ((outer_radius - bevel_depth) * math.cos(half_tooth), (outer_radius - bevel_depth) * math.sin(half_tooth)),
]
bevel_wedge = (
    cq.Workplane("XY")
    .polyline(bevel_pts)
    .close()
    .extrude(gear_width)
)

# Cut bevel for each tooth tip
for i in range(num_teeth):
    angle = i * 360.0 / num_teeth
    gear_body = gear_body.cut(
        bevel_wedge.rotate((0, 0, 0), (0, 0, 1), angle)
    )

# Add stepped shaft on back side (negative Z direction)
shaft_step1 = (
    cq.Workplane("XY")
    .circle(step1_radius)
    .extrude(step1_length)
    .translate((0, 0, -step1_length))
)
shaft_step2 = (
    cq.Workplane("XY")
    .circle(step2_radius)
    .extrude(step2_length)
    .translate((0, 0, -(step1_length + step2_length)))
)

result = gear_body.union(shaft_step1).union(shaft_step2)

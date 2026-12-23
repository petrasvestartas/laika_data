import cadquery as cq
import math

gear_module = 5
num_teeth = 20
gear_thickness = 8
hub_inner_radius = 12
hub_outer_radius = 20
hole_diameter = 4
num_hub_holes = 8
chamfer_size = 0.5

pitch_diameter = gear_module * num_teeth
addendum = gear_module
dedendum = 1.25 * gear_module
outer_radius = pitch_diameter / 2 + addendum
root_radius = pitch_diameter / 2 - dedendum

points = []
steps = num_teeth * 2
angle_step = 2 * math.pi / steps
for i in range(steps + 1):
    angle = i * angle_step
    radius = outer_radius if i % 2 == 0 else root_radius
    x = radius * math.cos(angle)
    y = radius * math.sin(angle)
    points.append((x, y))

gear_body = (
    cq.Workplane('XY')
    .polyline(points)
    .close()
    .extrude(gear_thickness)
)

hub = (
    cq.Workplane('XY')
    .circle(hub_inner_radius)
    .circle(hub_outer_radius)
    .extrude(gear_thickness)
)
gear_with_hub = gear_body.union(hub)

hole = (
    cq.Workplane('XY')
    .circle(hole_diameter / 2)
    .extrude(gear_thickness + 2)
)
hole_radius = (hub_inner_radius + hub_outer_radius) / 2
holes = (
    cq.Workplane('XY')
    .polarArray(hole_radius, num_hub_holes, 0, 360)
    .add(hole)
)
gear_with_holes = gear_with_hub.cut(holes)

result = (
    gear_with_holes
    .edges('>Z')
    .chamfer(chamfer_size)
)

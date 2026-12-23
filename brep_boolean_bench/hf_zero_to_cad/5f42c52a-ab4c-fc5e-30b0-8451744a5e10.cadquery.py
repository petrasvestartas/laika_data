import cadquery as cq
import math
gear_outer_radius = 45.0
gear_inner_radius = 30.0
gear_thickness = 12.0
number_of_teeth = 14
tooth_width_ratio = 0.6
chamfer_distance = 0.8
hub_hole_diameter = 8.0
angle_per_tooth = 2 * math.pi / number_of_teeth
tooth_angle = angle_per_tooth * tooth_width_ratio
root_angle = angle_per_tooth - tooth_angle
points = []
for i in range(number_of_teeth):
    start_angle = i * angle_per_tooth
    tip_angle = start_angle + root_angle + tooth_angle / 2
    points.append((gear_inner_radius * math.cos(start_angle), gear_inner_radius * math.sin(start_angle)))
    points.append((gear_outer_radius * math.cos(tip_angle), gear_outer_radius * math.sin(tip_angle)))
points.append((gear_inner_radius * math.cos(2*math.pi), gear_inner_radius * math.sin(2*math.pi)))
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(gear_thickness)
    .faces(">Z")
    .workplane()
    .hole(hub_hole_diameter)
    .edges("|Z")
    .chamfer(chamfer_distance)
)

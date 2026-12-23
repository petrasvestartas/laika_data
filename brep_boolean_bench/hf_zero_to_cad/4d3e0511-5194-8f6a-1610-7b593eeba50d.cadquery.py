import cadquery as cq
import math
module = 2.0
num_teeth = 20
pressure_angle_deg = 20.0
lead_angle_deg = 35.0
thickness = 15.0
bore_diameter = 8.0
set_screw_diameter = 4.0
chamfer_size = 0.5
pitch_diameter = module * num_teeth
addendum = module
dedendum = 1.25 * module
outer_diameter = pitch_diameter + 2 * addendum
root_diameter = pitch_diameter - 2 * dedendum
outer_radius = outer_diameter / 2.0
root_radius = root_diameter / 2.0
tooth_angle = 2 * math.pi / num_teeth
points = []
for i in range(num_teeth):
    a_start = i * tooth_angle
    a_end = a_start + tooth_angle
    points.append((root_radius * math.cos(a_start), root_radius * math.sin(a_start)))
    points.append((outer_radius * math.cos(a_start), outer_radius * math.sin(a_start)))
    points.append((outer_radius * math.cos(a_end), outer_radius * math.sin(a_end)))
    if i == num_teeth - 1:
        points.append((root_radius * math.cos(a_end), root_radius * math.sin(a_end)))
lead = (math.pi * pitch_diameter) / math.tan(math.radians(lead_angle_deg))
total_twist = (thickness / lead) * 360.0
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .twistExtrude(thickness, total_twist)
    .edges()
    .chamfer(chamfer_size)
    .faces(">Z")
    .workplane()
    .hole(bore_diameter)
    .faces(">Z")
    .workplane()
    .hole(set_screw_diameter)
)

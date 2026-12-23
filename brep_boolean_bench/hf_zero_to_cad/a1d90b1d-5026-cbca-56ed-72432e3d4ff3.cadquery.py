import cadquery as cq
import math
module = 3.0
num_teeth = 22
pitch_diameter = module * num_teeth
pitch_radius = pitch_diameter / 2.0
addendum = module
dedendum = 1.25 * module
outer_radius = pitch_radius + addendum
root_radius = pitch_radius - dedendum
gear_thickness = 10.0
central_hole_diameter = 12.0
set_screw_hole_diameter = 5.0
set_screw_offset = root_radius * 0.8
fillet_radius = 0.5
half_tooth_angle = math.pi / num_teeth
p1 = (root_radius * math.cos(-half_tooth_angle), root_radius * math.sin(-half_tooth_angle))
p2 = (outer_radius * math.cos(-half_tooth_angle), outer_radius * math.sin(-half_tooth_angle))
p3 = (outer_radius * math.cos(half_tooth_angle), outer_radius * math.sin(half_tooth_angle))
p4 = (root_radius * math.cos(half_tooth_angle), root_radius * math.sin(half_tooth_angle))
single_tooth = (
    cq.Workplane('XY')
    .polyline([p1, p2, p3, p4])
    .close()
)
gear_body = (
    single_tooth
    .polarArray(count=num_teeth, radius=0, startAngle=0, angle=360)
    .extrude(gear_thickness)
)
result = (
    gear_body
    .faces('>Z')
    .workplane()
    .hole(central_hole_diameter)
    .pushPoints([(set_screw_offset, 0), (-set_screw_offset, 0)])
    .hole(set_screw_hole_diameter)
    .edges('|Z')
    .fillet(fillet_radius)
)

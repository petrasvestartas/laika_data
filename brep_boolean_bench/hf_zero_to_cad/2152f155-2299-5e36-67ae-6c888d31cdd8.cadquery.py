import cadquery as cq
import math
module = 2.0
teeth_count = 24
pressure_angle_deg = 20.0
gear_thickness = 10.0
bore_diameter = 10.0
bolt_hole_diameter = 4.0
bolt_pattern_radius = 30.0
bolt_count = 4
pitch_diameter = module * teeth_count
pitch_radius = pitch_diameter / 2.0
addendum = module
dedendum = 1.25 * module
outer_radius = pitch_radius + addendum
root_radius = pitch_radius - dedendum
tooth_angle = 360.0 / teeth_count
half_tooth_angle = tooth_angle / 2.0
arc_steps = 8
root_arc_points = []
for i in range(arc_steps + 1):
    theta = -half_tooth_angle + i * tooth_angle / arc_steps
    rad = math.radians(theta)
    root_arc_points.append((root_radius * math.cos(rad), root_radius * math.sin(rad)))
outer_arc_points = []
for i in range(arc_steps + 1):
    theta = half_tooth_angle - i * tooth_angle / arc_steps
    rad = math.radians(theta)
    outer_arc_points.append((outer_radius * math.cos(rad), outer_radius * math.sin(rad)))
profile_points = []
profile_points.extend(root_arc_points)
profile_points.extend(outer_arc_points)
gear_blank = cq.Workplane('XY').circle(pitch_diameter / 2.0).extrude(gear_thickness)
tooth_cut = cq.Workplane('XY').polyline(profile_points).close().extrude(gear_thickness)
cutters = cq.Workplane('XY')
for i in range(teeth_count):
    angle = i * tooth_angle
    cutters = cutters.union(tooth_cut.rotate((0, 0, 0), (0, 0, 1), angle))
gear = gear_blank.cut(cutters)
gear = gear.faces('>Z').workplane().hole(bore_diameter)
gear = gear.faces('>Z').workplane().polarArray(count=bolt_count, radius=bolt_pattern_radius, angle=360.0/bolt_count, startAngle=0).hole(bolt_hole_diameter)
result = gear
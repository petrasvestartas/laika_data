import cadquery as cq
import math
profile_width = 20.0
profile_height = 10.0
wall_thickness = 2.0
bend_angle_deg = 30.0
bend_angle_rad = math.radians(bend_angle_deg)
centerline_radius = 40.0
fillet_radius = 3.0
chamfer_length = 1.0
hole_diameter = 5.0
hole_spacing = 12.0
slot_width = 6.0
slot_height = 4.0
slot_depth = 2.0
mid_angle = bend_angle_rad / 2.0
mid_x = centerline_radius * math.cos(mid_angle)
mid_y = centerline_radius * math.sin(mid_angle)
start_x = centerline_radius
start_y = 0.0
end_x = centerline_radius * math.cos(bend_angle_rad)
end_y = centerline_radius * math.sin(bend_angle_rad)
path = (
    cq.Workplane('XY')
    .moveTo(start_x, start_y)
    .threePointArc((mid_x, mid_y), (end_x, end_y))
    .wire()
)
profile = (
    cq.Workplane('XZ')
    .center(start_x, 0)
    .rect(profile_width, profile_height)
)
elbow = profile.sweep(path)
hollow_elbow = elbow.shell(-wall_thickness)
inner_fillet = hollow_elbow.faces('<X').edges().fillet(fillet_radius)
chamfered = inner_fillet.faces('>X').edges().chamfer(chamfer_length)
with_holes = chamfered
with_holes = with_holes.faces('>Y').workplane().rarray(hole_spacing, 0, 2, 1, center=True).hole(hole_diameter)
with_holes = with_holes.faces('<Y').workplane().rarray(hole_spacing, 0, 2, 1, center=True).hole(hole_diameter)
slot = with_holes.faces('>X').workplane().rect(slot_width, slot_height).extrude(slot_depth)
result = with_holes.union(slot)

import cadquery as cq
from math import sin, cos, radians

base_length = 70.0
base_width = 30.0
base_thickness = 5.0
base_corner_fillet = 2.0
mount_hole_dia = 5.0
mount_hole_spacing = 20.0

clip_wall = 4.0
clip_curve_radius = 20.0
clip_start_angle = -135
clip_end_angle = -45
clip_height = base_thickness

slot_length = 30.0
slot_width = 8.0


def clip_body(wall, height, curve_radius, start_ang, end_ang):
    left_ep = [cos(radians(start_ang)) * (curve_radius + wall), sin(radians(start_ang)) * (curve_radius + wall)]
    right_ep = [cos(radians(end_ang)) * (curve_radius + wall), sin(radians(end_ang)) * (curve_radius + wall)]
    left_ip = [cos(radians(start_ang)) * curve_radius, sin(radians(start_ang)) * curve_radius]
    mid_ip = [curve_radius, 0]
    right_ip = [cos(radians(end_ang)) * curve_radius, sin(radians(end_ang)) * curve_radius]
    path = (
        cq.Workplane('XY')
        .moveTo(*left_ep)
        .lineTo(*left_ip)
        .threePointArc(mid_ip, right_ip)
        .lineTo(*right_ep)
        .wire()
    )
    result = (
        cq.Workplane('XY')
        .center(*left_ep)
        .transformed(rotate=(90, -45, 0))
        .rect(wall, height)
        .sweep(path, transition='round')
        .edges('|Z')
        .fillet(wall/4)
    )
    return result

# Base plate with edge tagging
base = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_thickness)
    .edges('|Z')
    .tag('base_edges')
    .end()
)
# Add mounting holes
base = (
    base
    .faces('>Z')
    .workplane()
    .pushPoints([(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)])
    .hole(mount_hole_dia)
)
# Tag workplane for clip attachment
base = (
    base
    .faces('>Z')
    .workplane()
    .center(0, -base_width/2)
    .tag('clip_wp')
)
# Create clip geometry
clip = (
    clip_body(
        wall=clip_wall,
        height=clip_height,
        curve_radius=clip_curve_radius,
        start_ang=clip_start_angle,
        end_ang=clip_end_angle,
    )
    .translate((0, -base_width/2, base_thickness/2))
)
# Assemble base and clip
assembly = base.union(clip)
# Add slotted aperture
assembly = (
    assembly
    .workplaneFromTagged('clip_wp')
    .center(0, -base_width/4)
    .rect(slot_length, slot_width)
    .cutThruAll()
)
# Fillet base corners
assembly = (
    assembly
    .edges(tag='base_edges')
    .fillet(base_corner_fillet)
)
result = assembly
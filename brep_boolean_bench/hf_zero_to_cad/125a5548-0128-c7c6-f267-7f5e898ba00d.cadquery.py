import cadquery as cq
import math
channel_width = 80.0
channel_height = 30.0
channel_length = 100.0
wall_thickness = 5.0
rib_width = 12.0
rib_height = 8.0
fastener_diameter = 8.0
head_diameter = 14.0
head_angle = 90.0
chamfer_distance = 1.0
hole_offset_along_length = channel_length * 0.3
half_w = channel_width / 2.0
half_h = channel_height / 2.0
rib_top_y = rib_height / 2.0
rib_bottom_y = -rib_height / 2.0
pts = [
    (-half_w, -half_h),
    ( half_w, -half_h),
    ( half_w,  half_h),
    (-half_w,  half_h),
    (-half_w + wall_thickness,  half_h),
    (-half_w + wall_thickness,  rib_top_y),
    (-half_w - rib_width,     rib_top_y),
    (-half_w - rib_width,     rib_bottom_y),
    (-half_w + wall_thickness, rib_bottom_y),
    (-half_w + wall_thickness, -half_h),
    (-half_w, -half_h)
]
profile = cq.Workplane('XY').polyline(pts).close().extrude(channel_length)
hole_face = profile.faces('>X')
channel_hole = (hole_face.workplane()
    .center(hole_offset_along_length - channel_length/2, 0)
    .cskHole(fastener_diameter, head_diameter, head_angle, wall_thickness))
final = channel_hole.edges("|Z").chamfer(chamfer_distance)
result = final
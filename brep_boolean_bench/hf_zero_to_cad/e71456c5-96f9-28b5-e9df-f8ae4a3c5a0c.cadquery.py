import cadquery as cq
import math

plate_len = 80.0
plate_wid = 50.0
plate_thk = 10.0
channel_len = 60.0
channel_wid = 30.0
channel_depth = 15.0
chamfer_dist = 1.0
margin = (plate_len - channel_len) / 2.0

def half_ellipse_points(width, height, segments=12):
    a = width / 2.0
    b = height / 2.0
    pts = []
    for i in range(segments + 1):
        theta = -math.pi / 2 + i * math.pi / segments
        z = a * math.cos(theta)
        y = b * math.sin(theta) + b
        pts.append((y, z))
    return pts

profile_pts = half_ellipse_points(channel_wid, channel_depth)

result = (
    cq.Workplane("XY")
    .box(plate_len, plate_wid, plate_thk, centered=(True, True, False))
    .faces(">X")
    .workplane()
    .center(-plate_len/2 + margin + channel_len/2, 0)
    .polyline(profile_pts)
    .close()
    .extrude(-channel_len, combine='cut')
    .edges(">X and |Z")
    .chamfer(chamfer_dist)
)

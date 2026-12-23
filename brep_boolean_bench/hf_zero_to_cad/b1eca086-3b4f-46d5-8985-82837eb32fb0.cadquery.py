import cadquery as cq
from types import SimpleNamespace as Measures
import math

m = Measures(
    length=80.0,
    width=40.0,
    thickness=8.0,
    rib_height=6.0,
    rib_width=12.0,
    dovetail_top_width=6.0,
    dovetail_bottom_width=3.0,
    dovetail_length=30.0,
    dovetail_depth=4.0,
    dovetail_angle_deg=60.0,
    hole_diameter=4.5,
    hole_spacing=30.0,
    fillet_radius=1.0,
    chamfer_distance=0.8
)

angle_rad = math.radians(m.dovetail_angle_deg)
half_top = m.dovetail_top_width / 2.0
half_bottom = m.dovetail_bottom_width / 2.0
half_len = m.dovetail_length / 2.0
x_offset = m.dovetail_depth / math.tan(angle_rad)

base = (
    cq.Workplane("XY")
    .rect(m.length, m.width)
    .center(0, m.width/2 - m.rib_width/2)
    .rect(m.rib_width, m.rib_height)
    .extrude(m.thickness)
)

result = (
    base
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .polyline([
        (-half_len, half_top),
        (-half_len + x_offset, half_bottom),
        (half_len - x_offset, half_bottom),
        (half_len, half_top),
        (half_len, -half_top),
        (half_len - x_offset, -half_bottom),
        (-half_len + x_offset, -half_bottom),
        (-half_len, -half_top)
    ])
    .close()
    .cutBlind(m.dovetail_depth)
    .faces(">Z")
    .workplane()
    .pushPoints([(-m.hole_spacing, 0), (0, 0), (m.hole_spacing, 0)])
    .hole(m.hole_diameter)
    .edges(">Z")
    .chamfer(m.chamfer_distance)
    .edges()
    .fillet(m.fillet_radius)
)

import cadquery as cq
from math import radians, cos, sin

base_width = 80.0
base_depth = 40.0
base_thickness = 4.0
base_corner_radius = 5.0
latch_thickness = 2.0
latch_height = 30.0
latch_width = 6.0
latch_funnel_len = 5.0
hole_diameter = 6.0
countersink_diameter = 10.0
countersink_depth = 3.0
chamfer_distance = 1.2


def create_latch(wall_thickness, height, width, funnel_len):
    arc_radius = height / 2.0
    start_pt = (-arc_radius, -funnel_len)
    end_pt = (arc_radius, -funnel_len)
    mid_pt = (0, -funnel_len - arc_radius)
    path = (
        cq.Workplane('XY')
        .moveTo(*start_pt)
        .threePointArc(mid_pt, end_pt)
        .wire()
    )
    profile = (
        cq.Workplane('XY')
        .center(start_pt[0] + wall_thickness/2.0, start_pt[1])
        .rect(wall_thickness, width)
    )
    latch = profile.sweep(path, transition='round')
    return latch

base = (
    cq.Workplane('XY')
    .rect(base_width, base_depth)
    .extrude(base_thickness)
    .edges('|Z')
    .fillet(base_corner_radius)
    .faces('>Z')
    .workplane()
    .tag('base_top')
    .end()
)

latch = (
    create_latch(latch_thickness, latch_height, latch_width, latch_funnel_len)
    .translate((0, base_depth/2 + latch_funnel_len, base_thickness/2))
)

result = (
    base
    .union(latch)
    .workplaneFromTagged('base_top')
    .center(0, -base_depth/2 + 10)
    .hole(hole_diameter)
    .center(0, -base_depth/2 + 30)
    .cskHole(hole_diameter, countersink_diameter, countersink_depth)
    .edges('%Line')
    .chamfer(chamfer_distance)
)

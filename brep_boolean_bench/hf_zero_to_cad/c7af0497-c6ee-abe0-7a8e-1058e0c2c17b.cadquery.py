import cadquery as cq
from math import acos, degrees
from types import SimpleNamespace as Measures

params = Measures(
    linear_width=60.0,
    block_depth=20.0,
    block_height=25.0,
    arc_outer_diameter=80.0,
    groove_depth=5.0,
    groove_height=15.0,
    groove_fillet=1.5,
    top_fillet=2.0,
    vertical_fillet=2.0,
    holes=Measures(
        bolt_diameter=4.2,
        head_diameter=7.0,
        head_height=4.0,
        offset=15.0,
        depth_offset=7.0,
    )
)

params.arc_outer_radius = 0.5 * params.arc_outer_diameter
params.arc_center_diameter = params.arc_outer_diameter - params.block_depth
params.arc_center_radius = 0.5 * params.arc_center_diameter
params.arc_center_angle = degrees(acos((2 * params.arc_center_radius**2 - params.linear_width**2) / (2 * params.arc_center_radius**2)))
params.arc_secant_angle = 0.5 * (180 - params.arc_center_angle)

path = (
    cq.Workplane('XY')
    .radiusArc((params.linear_width, 0.0), params.arc_center_radius)
    .wire()
)

block = (
    cq.Workplane('XY')
    .transformed(rotate=(90, -params.arc_secant_angle, 0))
    .rect(params.block_depth, params.block_height)
    .sweep(path, transition='round')
    .edges('|Z')
    .fillet(params.vertical_fillet)
    .edges('>Z')
    .fillet(params.top_fillet)
)

groove_center_offset = (params.block_depth / 2) - (params.groove_depth / 2)

groove_profile = (
    cq.Workplane('XY')
    .transformed(rotate=(90, -params.arc_secant_angle, 0))
    .center(groove_center_offset, 0)
    .rect(params.groove_depth, params.groove_height)
)

groove_body = groove_profile.sweep(path, transition='round')
block = block.cut(groove_body)

# Fillet vertical edge at groove termination
block = (
    block.edges('|Z')
    .filter(lambda e: e.Center().x > (groove_center_offset - 0.2))
    .fillet(params.groove_fillet)
)

result = (
    block.faces('>Z')
    .workplane()
    .center(-params.holes.offset, -params.holes.depth_offset)
    .cboreHole(params.holes.bolt_diameter, params.holes.head_diameter, params.holes.head_height)
    .center(params.holes.offset * 2, params.holes.depth_offset * 2)
    .cboreHole(params.holes.bolt_diameter, params.holes.head_diameter, params.holes.head_height)
)

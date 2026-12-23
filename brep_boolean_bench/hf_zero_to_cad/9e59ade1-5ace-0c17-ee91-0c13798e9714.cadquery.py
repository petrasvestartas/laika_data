import cadquery as cq
import math

# Parameters
body_length = 80.0
outer_radius = 30.0
cavity_radius = 15.0
cavity_depth = 60.0
relief_port_radius = 5.0
relief_port_length = 20.0
relief_port_offset = 40.0
rim_thickness = 5.0
rib_thickness = 2.0
bevel_size = 1.0

# Main cylinder body
main_body = (
    cq.Workplane('XY')
    .circle(outer_radius)
    .extrude(body_length)
)

# Internal cylindrical cavity (axial)
inner_cavity = (
    cq.Workplane('XY')
    .center(0, body_length - cavity_depth / 2)
    .circle(cavity_radius)
    .extrude(cavity_depth)
)

body_with_cavity = main_body.cut(inner_cavity)

# Side pressure relief port (perpendicular cut)
relief_port = (
    cq.Workplane('YZ')
    .center(outer_radius, relief_port_offset)
    .circle(relief_port_radius)
    .extrude(relief_port_length)
)

body_with_port = body_with_cavity.cut(relief_port)

# Ribbed support rim (continuous band) at the top region
rim_band = (
    cq.Workplane('XY')
    .circle(outer_radius + rib_thickness)
    .circle(outer_radius)
    .extrude(rim_thickness)
    .translate((0, 0, body_length - rim_thickness))
)

result = body_with_port.union(rim_band)

# Small bevel on the outer vertical edge for safety
bevel_cut = (
    cq.Workplane('XY')
    .center(outer_radius - bevel_size/2, 0)
    .rect(bevel_size, bevel_size)
    .extrude(bevel_size)
    .translate((0, 0, body_length - bevel_size))
)
result = result.cut(bevel_cut)

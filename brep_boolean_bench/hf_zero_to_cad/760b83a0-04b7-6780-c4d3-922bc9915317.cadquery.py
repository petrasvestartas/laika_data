import cadquery as cq
from math import acos, degrees, pi
from types import SimpleNamespace as Measures

# Primary dimensions (max 100 units)
params = Measures(
    block_width = 60.0,          # width along X of secant
    block_depth = 20.0,          # thickness of block (Y direction)
    block_height = 25.0,         # height (Z direction)
    outer_arc_diameter = 100.0,  # overall outer arc diameter
    top_fillet_radius = 3.0,
    side_fillet_radius = 2.0,
    counterbore_diameter = 12.0,
    counterbore_depth = 5.0,
    through_hole_diameter = 6.0,
    hole_spacing = 30.0,
    chamfer_distance = 0.8
)
# Derived geometry
params.outer_arc_radius = 0.5 * params.outer_arc_diameter
# The inner radius is reduced by block depth (assuming depth is radial thickness)
params.inner_arc_radius = params.outer_arc_radius - params.block_depth
# Center angle for the arc defined by the block width (secant)
params.arc_center_angle = degrees(acos((2 * params.inner_arc_radius**2 - params.block_width**2) / (2 * params.inner_arc_radius**2)))
params.arc_secant_angle = 0.5 * (180 - params.arc_center_angle)

# Create the sweep path: an arc representing outer profile
arc_path = (
    cq.Workplane('XY')
    .radiusArc((params.block_width, 0), params.inner_arc_radius)
    .wire()
)

# Build the block by sweeping a rectangle profile along the arc path
block = (
    cq.Workplane('XY')
    .transformed(rotate=(90, -params.arc_secant_angle, 0))
    .rect(params.block_depth, params.block_height)
    .sweep(arc_path, transition='round')
    .edges('|Z')
    .fillet(params.side_fillet_radius)
    .edges('>Z')
    .fillet(params.top_fillet_radius)
)

# Add counterbore holes on the top face, spaced symmetrically across width
# Define a workplane on the top face
result = (
    block
    .faces('>Z')
    .workplane()
    .center(-params.hole_spacing/2, params.block_depth/2)
    .cskHole(params.through_hole_diameter, params.counterbore_diameter, params.counterbore_depth)
    .center(params.hole_spacing, 0)
    .cskHole(params.through_hole_diameter, params.counterbore_diameter, params.counterbore_depth)
    .edges('>Z').chamfer(params.chamfer_distance)
)

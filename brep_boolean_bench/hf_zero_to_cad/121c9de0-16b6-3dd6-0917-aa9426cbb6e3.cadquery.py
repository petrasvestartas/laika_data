import cadquery as cq
import math
from types import SimpleNamespace as NS

params = NS(
    chord_length = 45.0,
    block_thickness = 10.0,
    block_depth = 12.0,
    outer_diameter = 90.0,
    top_chamfer = 0.8,
    side_chamfer = 0.6,
    pocket_width = 20.0,
    pocket_depth = 8.0,
    pocket_reduction = 4.0,
    hole_diameter = 4.0,
    hole_pattern_radius = 22.0,
    hole_count = 8
)

params.outer_radius = params.outer_diameter / 2.0
# radius of arc center line (mid thickness)
params.arc_center_radius = params.outer_radius - params.block_thickness / 2.0
# compute central angle of the chord using law of cosines
cos_theta = (2 * params.arc_center_radius ** 2 - params.chord_length ** 2) / (2 * params.arc_center_radius ** 2)
params.arc_center_angle = math.degrees(math.acos(cos_theta))
params.arc_secant_angle = 0.5 * (180.0 - params.arc_center_angle)

# Build the sweep path (arc) for the block
path = (
    cq.Workplane("XY")
    .radiusArc((params.chord_length, 0.0), params.arc_center_radius)
    .wire()
)

result = (
    cq.Workplane("XY")
    .transformed(rotate = (90, -params.arc_secant_angle, 0))
    .rect(params.block_thickness, params.block_depth)
    .sweep(path, transition = "round")
    .edges("|Z")
    .chamfer(params.side_chamfer)
    .edges("<Z")
    .chamfer(params.top_chamfer)
    # Reduced thickness pocket
    .faces(">Z")
    .workplane()
    .center(0, params.chord_length / 4)
    .rect(params.pocket_width, params.pocket_depth)
    .cutBlind(params.pocket_reduction)
    # Circular pattern of through holes on top face
    .faces(">Z")
    .workplane()
    .rarray(params.hole_pattern_radius, 0, params.hole_count, 1)
    .hole(params.hole_diameter)
)

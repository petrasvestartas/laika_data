import cadquery as cq
import math

main_pipe_radius = 12.0
branch_pipe_radius = 8.0
main_pipe_length = 80.0
branch_pipe_length = 60.0
wall_thickness = 2.0
chamfer_distance = 0.8
bolt_hole_radius = 2.5
bolt_hole_clearance = 0.5
bolt_hole_length = wall_thickness + 2 * bolt_hole_clearance
bolt_pattern_radius = main_pipe_radius - wall_thickness / 2.0
bolt_angles = [0, 120, 240]

# Main vertical pipe
main_pipe = (
    cq.Workplane("XY")
    .circle(main_pipe_radius)
    .extrude(main_pipe_length)
)

# Horizontal branch pipe (along X) intersecting at side of main pipe
branch_pipe = (
    cq.Workplane("YZ")
    .circle(branch_pipe_radius)
    .extrude(branch_pipe_length)
    .translate((0, main_pipe_radius, main_pipe_length / 2.0))
)

# Union to form solid tee
solid_tee = main_pipe.union(branch_pipe)

# Chamfer external vertical edges before shelling
solid_tee = solid_tee.edges("|Z").chamfer(chamfer_distance)

# Shell to create uniform wall thickness
hollow_tee = solid_tee.shell(-wall_thickness)

# Cut bolt holes around main pipe
result = hollow_tee
for angle in bolt_angles:
    rad = math.radians(angle)
    offset_x = bolt_pattern_radius * math.cos(rad)
    offset_y = bolt_pattern_radius * math.sin(rad)
    hole = (
        cq.Workplane("YZ")
        .circle(bolt_hole_radius)
        .extrude(bolt_hole_length, both=True)
        .rotate((0, 0, 0), (0, 0, 1), angle)
        .translate((offset_x, offset_y, main_pipe_length / 2.0))
    )
    result = result.cut(hole)

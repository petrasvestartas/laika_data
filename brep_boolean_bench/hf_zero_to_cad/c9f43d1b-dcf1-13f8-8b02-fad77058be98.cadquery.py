import cadquery as cq

pipe_diameter = 30
branch_diameter = 30
wall_thickness = 3
main_pipe_length = 80
branch_length = 40
hole_diameter = 5
hole_spacing = 10
hole_offset = (pipe_diameter / 2) - wall_thickness / 2
chamfer_dist = 0.5

# Main pipe along X axis
main_cyl = (
    cq.Workplane("YZ")
    .center(-main_pipe_length / 2, 0)
    .circle(pipe_diameter / 2)
    .extrude(main_pipe_length)
)
# Branch pipe along Y axis, intersecting at origin
branch_cyl = (
    cq.Workplane("XZ")
    .center(0, -branch_length / 2)
    .circle(branch_diameter / 2)
    .extrude(branch_length)
)
solid_tee = main_cyl.union(branch_cyl)
# Hollow the tee to obtain pipe wall thickness
hollow_tee = solid_tee.shell(-wall_thickness)
# Apply chamfer to all outer edges for deburring
chamfered_tee = hollow_tee.edges(">Z or <Z or >Y or <Y").chamfer(chamfer_dist)
# Positions for four equally spaced through holes on the branch surface
hole_positions = [-(hole_spacing * 1.5), -(hole_spacing * 0.5), hole_spacing * 0.5, hole_spacing * 1.5]
result = chamfered_tee
for y_pos in hole_positions:
    hole = (
        cq.Workplane("YZ")
        .center(y_pos, hole_offset)
        .circle(hole_diameter / 2)
        .extrude(pipe_diameter + 2 * wall_thickness)
    )
    result = result.cut(hole)

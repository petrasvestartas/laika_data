import cadquery as cq

# Parameters
pipe_diameter = 30.0
pipe_thickness = 2.0
pipe_outer_radius = pipe_diameter / 2.0
pipe_inner_radius = pipe_outer_radius - pipe_thickness
main_pipe_length = 80.0
branch_pipe_length = 50.0
flange_outer_diameter = 80.0
flange_outer_radius = flange_outer_diameter / 2.0
flange_inner_radius = pipe_outer_radius  # flush with branch pipe radius for solid merge
flange_thickness = 8.0
hole_diameter = 4.0
hole_pattern_radius = flange_outer_radius - 10.0
hole_pattern_count = 12
chamfer_size = 1.0

# Main pipe along Z axis
main_pipe = (
    cq.Workplane("XY")
    .circle(pipe_outer_radius)
    .extrude(main_pipe_length)
)

# Branch pipe along X axis, starting at origin extending positive X
branch_pipe = (
    cq.Workplane("YZ")
    .circle(pipe_outer_radius)
    .extrude(branch_pipe_length)
)

# Union of intersecting pipes to form tee body
tee_body = main_pipe.union(branch_pipe)

# Flange on positive X side of branch pipe
flange_plane = (
    cq.Workplane("XY")
    .transformed(offset=(branch_pipe_length/2.0, 0, 0), rotate=(0, 90, 0))
)
flange = (
    flange_plane
    .circle(flange_outer_radius)
    .circle(flange_inner_radius)
    .extrude(flange_thickness)
)

# Assemble full part (should be single solid after union)
full_part = tee_body.union(flange)

# Apply chamfer to outer flange edge
full_part = (
    full_part
    .edges(">X")
    .chamfer(chamfer_size)
)

# Patterned clearance holes on flange face
result = (
    full_part
    .faces(">X")
    .workplane()
    .polarArray(count=hole_pattern_count, startAngle=0, angle=360, radius=hole_pattern_radius)
    .hole(hole_diameter)
)

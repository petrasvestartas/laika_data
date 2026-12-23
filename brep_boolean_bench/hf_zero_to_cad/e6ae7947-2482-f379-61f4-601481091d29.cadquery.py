import cadquery as cq

# Parameters
total_height = 80.0
step_height = 8.0
base_width = 50.0
base_depth = 30.0
width_decrement_factor = 0.85
depth_decrement_factor = 0.9
rotation_per_step = 5.0
hole_diameter = 4.0
hole_spacing_x = 12.0
hole_spacing_y = 12.0
hole_rows = 3
hole_cols = 4
chamfer_size = 1.0

# Base solid
result = cq.Workplane("XY").rect(base_width, base_depth).extrude(step_height)

current_width = base_width
current_depth = base_depth
current_height = step_height
current_rotation = 0.0

while current_height + step_height <= total_height:
    next_width = current_width * width_decrement_factor
    next_depth = current_depth * depth_decrement_factor
    result = (
        result.faces(">Z")
        .rect(current_width, current_depth)
        .workplane()
        .transformed(offset=(0, 0, step_height), rotate=(0, 0, current_rotation))
        .rect(next_width, next_depth)
        .loft(combine=True)
    )
    current_width = next_width
    current_depth = next_depth
    current_height += step_height
    current_rotation += rotation_per_step

# Chamfer vertical edges
result = result.edges("|Z").chamfer(chamfer_size)

# Fastener hole pattern on +Y face
result = result.faces(">Y").workplane().rarray(hole_spacing_x, hole_spacing_y, hole_cols, hole_rows).hole(hole_diameter)

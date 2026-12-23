import cadquery as cq

# Primary dimensions
base_length = 80.0
base_width = 60.0
base_thickness = 5.0
frame_offset = 5.0
frame_wall_thickness = 4.0
frame_height = 10.0
boss_radius = 8.0
boss_extra_height = 5.0
hole_diameter = 4.0
hole_margin = 10.0
grid_rows = 2
grid_cols = 4
chamfer_distance = 0.5

# Derived dimensions
frame_outer_length = base_length - 2 * frame_offset
frame_outer_width = base_width - 2 * frame_offset
frame_inner_length = frame_outer_length - 2 * frame_wall_thickness
frame_inner_width = frame_outer_width - 2 * frame_wall_thickness
boss_total_height = base_thickness + frame_height + boss_extra_height

# Compute hole positions within inner frame area
x_spacing = (frame_inner_length - 2 * hole_margin) / (grid_cols - 1) if grid_cols > 1 else 0
y_spacing = (frame_inner_width - 2 * hole_margin) / (grid_rows - 1) if grid_rows > 1 else 0
hole_positions = []
for i in range(grid_cols):
    x = -frame_inner_length/2 + hole_margin + i * x_spacing
    for j in range(grid_rows):
        y = -frame_inner_width/2 + hole_margin + j * y_spacing
        hole_positions.append((x, y))

# Base plate
base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges("|Z").fillet(0.5)
)

# Raised frame (hollow)
frame = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .rect(frame_outer_length, frame_outer_width)
    .extrude(frame_height)
    .edges("|Z").chamfer(chamfer_distance)
    .faces(">Z")
    .workplane()
    .rect(frame_inner_length, frame_inner_width)
    .cutBlind(-frame_height)
)

# Central boss
boss = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .circle(boss_radius)
    .extrude(boss_total_height - base_thickness)
)

# Combine everything
combined = base.union(frame).union(boss)

# Drill screw holes through base and frame (avoiding boss region)
result = (
    combined
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

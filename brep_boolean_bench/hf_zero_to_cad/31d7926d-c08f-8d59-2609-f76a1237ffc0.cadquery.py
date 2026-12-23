import cadquery as cq

# Parameters
base_length = 80.0
base_width = 60.0
base_thickness = 5.0
wall_thickness = 1.0
perimeter_height = 8.0
perimeter_thickness = 4.0
chamfer_size = 0.5
screw_hole_diameter = 3.0
countersink_diameter = 6.0
countersink_angle = 82.0
hole_spacing = 12.0

# Base shell
base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .shell(-wall_thickness)
)

# Raised rectangular perimeter (frame)
outer_frame = cq.Workplane("XY").box(base_length, base_width, perimeter_height, centered=(True, True, False))
inner_cut = cq.Workplane("XY").box(
    base_length - 2 * perimeter_thickness,
    base_width - 2 * perimeter_thickness,
    perimeter_height + 0.2,
    centered=(True, True, False),
)
frame = outer_frame.cut(inner_cut)

# Combine base and frame
combined = base.union(frame)

# Chamfer top outer edges of perimeter
combined = combined.edges(">Z").chamfer(chamfer_size)

# Hole positions (linear series of six)
hole_positions = [((i - 2.5) * hole_spacing, 0) for i in range(6)]

total_depth = base_thickness + perimeter_height + 0.5

# Add countersunk holes
combined = (
    combined.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .cskHole(screw_hole_diameter, countersink_diameter, countersink_angle, total_depth)
)

result = combined

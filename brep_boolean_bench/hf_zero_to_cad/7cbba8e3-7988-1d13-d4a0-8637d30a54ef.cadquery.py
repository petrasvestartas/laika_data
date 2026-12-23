import cadquery as cq

bracket_width = 60.0
bracket_height = 40.0
bracket_thickness = 8.0
pocket_width = 30.0
pocket_height = 20.0
pocket_depth = 4.0
pocket_radius = 5.0
hole_diameter = 3.0
hole_spacing_x = 12.0
hole_spacing_y = 12.0
hole_rows = 2
hole_cols = 3
hole_depth = 6.0
chamfer_size = 1.0

pocket_center_x = 0.0
pocket_center_y = 0.0

base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(bracket_thickness)
)

pocket_cut = (
    base
    .faces(">Z")
    .workplane()
    .center(pocket_center_x, pocket_center_y)
    .rect(pocket_width, pocket_height)
    .cutBlind(pocket_depth)
    .edges("|Z")
    .fillet(pocket_radius)
)

# Create blind hole pattern on top surface
points = []
start_x = - (hole_cols - 1) * hole_spacing_x / 2
start_y = - (hole_rows - 1) * hole_spacing_y / 2
for i in range(hole_cols):
    for j in range(hole_rows):
        points.append((start_x + i * hole_spacing_x, start_y + j * hole_spacing_y))

with_holes = (
    pocket_cut
    .faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter, hole_depth)
)

# Apply chamfer to outer edges (excluding vertical interior edges)
result = (
    with_holes
    .edges("|X or |Y")
    .chamfer(chamfer_size)
)

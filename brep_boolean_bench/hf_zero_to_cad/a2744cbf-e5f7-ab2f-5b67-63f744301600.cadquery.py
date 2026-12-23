import cadquery as cq

frame_outer_width = 80.0
frame_outer_height = 60.0
frame_thickness = 5.0
frame_height = 20.0
honeycomb_hex_radius = 4.0
honeycomb_wall_thickness = 0.8
fillet_radius = 2.0
hole_diameter = 3.0
hole_pattern_rows = 2
hole_pattern_cols = 2
hole_spacing_x = 30.0
hole_spacing_y = 20.0
center_hole_offset = (0, 0)

# Base rectangular solid
result = (
    cq.Workplane("XY")
    .rect(frame_outer_width, frame_outer_height)
    .extrude(frame_height)
)
# Apply peripheral fillet
result = result.edges("|Z").fillet(fillet_radius)

# Define interior region for honeycomb (margin from outer edges)
interior_margin = frame_thickness
interior_width = frame_outer_width - 2 * interior_margin
interior_height = frame_outer_height - 2 * interior_margin
hex_width = 2 * honeycomb_hex_radius
hex_vert = honeycomb_hex_radius * 1.7320508075688772
points = []
row = 0
while row * hex_vert < interior_height:
    y = -interior_height / 2 + row * hex_vert + hex_vert / 2
    col_offset = 0 if row % 2 == 0 else hex_width / 2
    col = 0
    while col * hex_width + col_offset < interior_width:
        x = -interior_width / 2 + col * hex_width + col_offset + hex_width / 2
        points.append((x, y))
        col += 1
    row += 1

# Cut hexagonal voids to create honeycomb core
void_radius = honeycomb_hex_radius - honeycomb_wall_thickness / 2.0
for pt in points:
    result = (
        result
        .workplane(offset=0)
        .center(pt[0], pt[1])
        .polygon(6, void_radius)
        .cutBlind(-frame_height)
    )

# Create five through holes: four on a rectangular grid and one central
hole_positions = []
start_x = -hole_spacing_x / 2
start_y = -hole_spacing_y / 2
for i in range(hole_pattern_cols):
    for j in range(hole_pattern_rows):
        hole_positions.append((start_x + i * hole_spacing_x, start_y + j * hole_spacing_y))
hole_positions.append(center_hole_offset)

result = (
    result
    .faces("<Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

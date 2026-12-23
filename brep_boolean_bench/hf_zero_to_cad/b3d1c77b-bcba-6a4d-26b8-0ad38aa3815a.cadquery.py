import cadquery as cq

# Parameters
block_length = 80.0
block_width = 50.0
block_height = 20.0
corner_fillet_radius = 5.0
edge_chamfer_distance = 2.0
central_pocket_dia = 30.0
notch_width = 10.0
notch_depth = 8.0
hole_diameter = 6.0
hole_depth = 12.0
hole_rows = 2
hole_cols = 3
hole_spacing_x = 20.0
hole_spacing_y = 15.0
rib_width = 5.0
rib_height = 8.0
rib_spacing = 25.0

# Base block via composite sketch
result = (
    cq.Workplane("XY")
    .sketch()
    .rect(block_length, block_width)
    .circle(central_pocket_dia/2)
    .finalize()
    .extrude(block_height)
)

# Remove material to create blind central pocket
result = (
    result.faces(">Z")
    .workplane()
    .circle(central_pocket_dia/2)
    .cutBlind(block_height - edge_chamfer_distance)
)

# Front notch cut (blind)
result = (
    result.faces(">Y")
    .workplane()
    .rect(notch_width, block_height)
    .cutBlind(notch_depth)
)

# Fillet rear lower corner edges (intersection of -Y, -Z, and parallel to X)
result = (
    result.edges("|X and <Y and <Z")
    .fillet(corner_fillet_radius)
)

# Chamfer all vertical edges
result = (
    result.edges("|Z")
    .chamfer(edge_chamfer_distance)
)

# Add ribs on top face for stiffness
for i in range(2):
    result = (
        result.faces(">Z")
        .workplane()
        .center(-block_length/2 + rib_spacing + i*(rib_spacing+rib_width), 0)
        .rect(rib_width, rib_height)
        .extrude(block_height/4)
    )

# Generate six blind tapped holes on top face
hole_positions = []
start_x = -((hole_cols-1)*hole_spacing_x)/2
start_y = -((hole_rows-1)*hole_spacing_y)/2
for r in range(hole_rows):
    for c in range(hole_cols):
        hole_positions.append((start_x + c*hole_spacing_x, start_y + r*hole_spacing_y))

for (x, y) in hole_positions:
    result = (
        result.faces(">Z")
        .workplane()
        .center(x, y)
        .cskHole(hole_diameter, hole_depth, hole_diameter*1.5, 82)
    )

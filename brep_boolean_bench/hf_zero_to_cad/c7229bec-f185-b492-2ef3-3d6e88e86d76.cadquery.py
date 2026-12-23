import cadquery as cq

# Primary dimensions (max 100 units)
block_length = 80.0
block_width = 60.0
block_height = 20.0
chamfer_size = 1.0

# Blind holes
blind_hole_dia = 5.0
blind_hole_depth = 8.0
blind_hole_spacing = 30.0
blind_hole_offset_y = 0.0

# Corner mounting holes (through)
corner_hole_dia = 4.0
corner_hole_edge_margin = 10.0

# Boss for bolt head
boss_dia = 12.0
boss_height = 5.0
head_hex_flat = 14.0  # distance across flats of hex socket
head_depth = 4.0

# Composite sketch for base block: rectangle with central semicircle protrusion
base_sketch = (
    cq.Sketch()
    .rect(block_length, block_width)  # main rectangle
    .circle(boss_dia)  # central circle to create a protrusion area
)

# Create base solid by extruding the composite sketch
result = (
    cq.Workplane("XY")
    .placeSketch(base_sketch)
    .extrude(block_height)
)

# Apply chamfer on all outer vertical edges for safety
result = result.edges("|Z").chamfer(chamfer_size)

# Add through corner mounting holes (four corners)
corner_x = block_length/2 - corner_hole_edge_margin
corner_y = block_width/2 - corner_hole_edge_margin
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints([(-corner_x, -corner_y), (corner_x, -corner_y), (corner_x, corner_y), (-corner_x, corner_y)])
    .hole(corner_hole_dia)
)

# Add two blind holes on top surface, spaced symmetrically about center
blind_x_offset = blind_hole_spacing/2
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints([(-blind_x_offset, blind_hole_offset_y), (blind_x_offset, blind_hole_offset_y)])
    .hole(blind_hole_dia, blind_hole_depth)
)

# Add boss for bolt head on top surface, centered
result = (
    result.faces(">Z")
    .workplane()
    .circle(boss_dia/2)
    .extrude(boss_height)
)

# Create hex socket counterbore in boss
hex_radius = head_hex_flat / (2 * 0.866025403784)  # convert flat to radius
result = (
    result.faces(">Z")
    .workplane()
    .polygon(6, head_hex_flat)
    .cutBlind(-head_depth)
)

# Add a recessed pocket around boss (cylindrical) for clearance
clearance_radius = boss_dia/2 + 2.0
clearance_depth = 2.0
result = (
    result.faces(">Z")
    .workplane()
    .circle(clearance_radius)
    .cutBlind(-clearance_depth)
)

import cadquery as cq
import math

# Parameters
block_length = 80.0
block_width = 50.0
block_height = 20.0
hex_flat_to_flat = 12.0
hex_depth = block_height
pin_hole_dia = 4.0
pin_spacing_x = 25.0
pin_spacing_y = 15.0
pin_rows = 2
pin_cols = 3
mount_hole_dia = 6.0
mount_spacing_x = 60.0
mount_spacing_y = 30.0
chamfer_size = 0.5
rib_thickness = 4.0
rib_height = 20.0

# Base block
result = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_height, centered=True)
)

# Chamfer vertical edges early to avoid short edges later
result = result.edges("|Z").chamfer(chamfer_size)

# Hexagonal cutout centered on block
hex_radius = hex_flat_to_flat / (2 * math.cos(math.radians(30)))
hex_sketch = cq.Sketch().regularPolygon(hex_radius, 6)
result = (
    result
    .faces("<Z")
    .workplane()
    .placeSketch(hex_sketch)
    .cutBlind(-hex_depth)
)

# Four mounting holes on top face
mount_positions = [
    (-mount_spacing_x/2, -mount_spacing_y/2),
    ( mount_spacing_x/2, -mount_spacing_y/2),
    (-mount_spacing_x/2,  mount_spacing_y/2),
    ( mount_spacing_x/2,  mount_spacing_y/2),
]
for x, y in mount_positions:
    result = (
        result
        .faces(">Z")
        .workplane()
        .center(x, y)
        .hole(mount_hole_dia)
    )

# Alignment pin pattern on top face
start_x = -(pin_cols-1)*pin_spacing_x/2
start_y = -(pin_rows-1)*pin_spacing_y/2
for i in range(pin_cols):
    for j in range(pin_rows):
        cx = start_x + i*pin_spacing_x
        cy = start_y + j*pin_spacing_y
        result = (
            result
            .faces(">Z")
            .workplane()
            .center(cx, cy)
            .hole(pin_hole_dia)
        )

# Add ribs on longer sides for stiffness
result = (
    result
    .faces("<Y")
    .workplane()
    .rect(rib_height, rib_thickness)
    .extrude(rib_thickness)
)
result = (
    result
    .faces(">Y")
    .workplane()
    .rect(rib_height, rib_thickness)
    .extrude(rib_thickness)
)

# Fillet top edges for safety
result = result.edges(">Z").fillet(0.5)

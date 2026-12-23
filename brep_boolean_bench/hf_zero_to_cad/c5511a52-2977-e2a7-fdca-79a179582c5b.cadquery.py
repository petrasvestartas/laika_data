import cadquery as cq

# Parameters
block_length = 80.0
block_width = 60.0
block_height = 30.0
pocket_radius = 12.0
pocket_depth = block_height * 0.6
clearance_hole_diameter = 6.0
hole_spacing_x = 30.0
hole_spacing_y = 20.0
fillet_radius = 0.8
chamfer_distance = 0.5
rib_thickness = 5.0
rib_height = block_height * 0.8

# Base block
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Circular pocket on top face using offset workplane
result = (
    result.workplane(offset=block_height)
    .center(0, 0)
    .circle(pocket_radius)
    .cutBlind(-pocket_depth)
)

# Clearance holes pattern on top face
start_x = -hole_spacing_x / 2
start_y = -hole_spacing_y / 2
hole_positions = [
    (start_x, start_y),
    (start_x + hole_spacing_x, start_y),
    (start_x, start_y + hole_spacing_y),
    (start_x + hole_spacing_x, start_y + hole_spacing_y),
]
for x, y in hole_positions:
    result = (
        result.workplane(offset=block_height)
        .center(x, y)
        .hole(clearance_hole_diameter)
    )

# Reinforcing rib on the +Y side (plate covering full width)
rib = (
    cq.Workplane("XZ")
    .rect(block_length, rib_height)
    .extrude(rib_thickness)
    .translate((0, block_width / 2 + rib_thickness / 2, rib_height / 2))
)
result = result.union(rib)

# Chamfer edges normal to Z for assembly clearance (before fillet)
result = result.edges("<Z or >Z").chamfer(chamfer_distance)

# Fillet all outer edges
result = result.edges().fillet(fillet_radius)

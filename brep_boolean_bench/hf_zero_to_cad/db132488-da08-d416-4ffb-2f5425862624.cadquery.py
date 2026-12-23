import cadquery as cq
import math

# Primary dimensions (max 100 units)
block_length = 80.0
block_width = 60.0
block_height = 20.0
hex_flat_across = 8.0  # across flats of each hexagonal hole
draft_angle_deg = math.degrees(math.atan(0.3))  # ≈16.7° draft per depth
hole_array_radius = 30.0
hole_count = 8
chamfer_distance = 1.0
mount_hole_diameter = 5.0
mount_hole_spacing = 40.0
rib_thickness = 4.0
rib_width = block_width * 0.6
rib_height = 5.0

# Helper: vertex radius of a regular hexagon from across‑flats
hex_vertex = hex_flat_across / math.sqrt(3)

# Base block
result = (
    cq.Workplane('XY')
    .box(block_length, block_width, block_height)
)

# Global edge chamfer for safety
result = result.edges().chamfer(chamfer_distance)

# Central rib on top face
result = (
    result.faces('>Z')
    .workplane()
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

# Symmetric mounting holes on top face
result = (
    result.faces('>Z')
    .workplane()
    .pushPoints([(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)])
    .hole(mount_hole_diameter)
)

# Hexagonal holes arranged in a circular pattern with draft
result = (
    result.faces('>Z')
    .workplane()
    .polarArray(hole_array_radius, 0, 360, hole_count)
    .polygon(6, hex_vertex)
    .cutBlind(-block_height, taper=draft_angle_deg)
)

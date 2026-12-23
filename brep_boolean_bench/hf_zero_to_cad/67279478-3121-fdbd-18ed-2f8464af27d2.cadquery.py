import cadquery as cq

# Parameters
plate_length = 80.0  # X dimension
plate_width = 60.0   # Y dimension
plate_thickness = 6.0
hex_flat = 5.0       # distance across flats of hex hole
hex_radius = hex_flat / 2.0
hex_pitch = hex_flat * 1.2  # center-to-center spacing
edge_margin = 8.0   # distance from plate edge to first hex row/col
chamfer_dist = 1.0
mount_hole_dia = 4.0
mount_hole_offset = 5.0

# Base plate with chamfer on vertical edges
base_plate = (
    cq.Workplane("XY")
    .box(plate_length, plate_width, plate_thickness)
    .edges("|Z")
    .chamfer(chamfer_dist)
)

# Generate hex lattice points
cols = int((plate_length - 2 * edge_margin) // hex_pitch)
rows = int((plate_width - 2 * edge_margin) // (hex_pitch * 0.86602540378))
points = []
for r in range(rows):
    y = -plate_width/2 + edge_margin + r * hex_pitch * 0.86602540378
    x_offset = (hex_pitch/2) if (r % 2) else 0.0
    for c in range(cols):
        x = -plate_length/2 + edge_margin + x_offset + c * hex_pitch
        points.append((x, y))

# Cut hexagonal holes through plate
plate_with_hex = (
    base_plate
    .pushPoints(points)
    .polygon(6, hex_radius)
    .cutBlind(-plate_thickness)
)

# Add mounting holes at four corners
mount_points = [
    ( plate_length/2 - mount_hole_offset,  plate_width/2 - mount_hole_offset),
    (-plate_length/2 + mount_hole_offset,  plate_width/2 - mount_hole_offset),
    ( plate_length/2 - mount_hole_offset, -plate_width/2 + mount_hole_offset),
    (-plate_length/2 + mount_hole_offset, -plate_width/2 + mount_hole_offset)
]
result = (
    plate_with_hex
    .pushPoints(mount_points)
    .cboreHole(mount_hole_dia, mount_hole_dia/2, plate_thickness)
)

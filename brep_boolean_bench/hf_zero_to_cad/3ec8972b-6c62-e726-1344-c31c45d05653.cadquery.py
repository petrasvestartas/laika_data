import cadquery as cq
from cadquery import selectors as sel

# Dimensions (max 100 units)
block_length = 80.0
block_width = 50.0
block_height = 30.0
central_bore_diameter = 15.0
rib_thickness = 4.0
rib_width = 10.0
rib_margin = 8.0
chamfer_size = 0.8
mount_hole_diameter = 6.0
mount_hole_offset = 10.0

# Derived dimensions
rib_length_x = block_length - 2 * rib_margin
rib_length_y = block_width - 2 * rib_margin

# Base solid
result = (
    cq.Workplane('XY')
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Chamfer outer vertical edges (before adding ribs)
result = result.edges('|Z').chamfer(chamfer_size)

# Central through bore
result = result.faces('>Z').workplane().hole(central_bore_diameter)

# Ribs on X faces
for face_selector in ('>X', '<X'):
    result = (
        result
        .faces(face_selector)
        .workplane()
        .rect(rib_length_x, rib_width)
        .extrude(rib_thickness)
    )

# Ribs on Y faces
for face_selector in ('>Y', '<Y'):
    result = (
        result
        .faces(face_selector)
        .workplane()
        .rect(rib_width, rib_length_y)
        .extrude(rib_thickness)
    )

# Mounting holes at corners on bottom face
corner_x = block_length/2 - mount_hole_offset
corner_y = block_width/2 - mount_hole_offset
result = (
    result
    .faces('<Z')
    .workplane()
    .pushPoints([
        (corner_x, corner_y),
        (-corner_x, corner_y),
        (-corner_x, -corner_y),
        (corner_x, -corner_y)
    ])
    .hole(mount_hole_diameter)
)

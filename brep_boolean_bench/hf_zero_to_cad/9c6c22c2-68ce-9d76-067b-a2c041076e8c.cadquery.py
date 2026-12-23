import cadquery as cq

plate_length = 100.0
plate_width = 80.0
plate_thickness = 8.0
pocket_length = 60.0
pocket_width = 40.0
pocket_depth = 4.0
hole_diameter = 13.0
hole_spacing_x = 30.0
hole_spacing_y = 30.0
hole_offset_x = -hole_spacing_x / 2
hole_offset_y = -hole_spacing_y / 2
chamfer_size = 1.0
rib_thickness = 4.0
rib_width = 6.0
rib_length = 30.0
rib_height = 3.0
rib_spacing = 20.0

# Base plate
base = (
    cq.Workplane("XY")
    .sketch()
    .rect(plate_length, plate_width)
    .finalize()
    .extrude(plate_thickness)
)

# Recessed pocket cut
pocket = (
    base.faces(">Z").workplane()
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
)

# Clearance holes pattern (8 holes, 2 rows x 4 columns)
holes = (
    pocket.faces(">Z").workplane()
    .rarray(hole_spacing_x, hole_spacing_y, 4, 2, center=True)
    .hole(hole_diameter)
)

# Add ribs on bottom for stiffness
rib_positions = [(-plate_length/2 + rib_spacing, 0), (plate_length/2 - rib_spacing, 0)]
rib_body = holes
for xpos, ypos in rib_positions:
    rib_body = (
        rib_body.faces("<Z").workplane()
        .center(xpos, ypos)
        .rect(rib_width, rib_length)
        .extrude(-rib_height)
    )

# Chamfer outer edges
result = (
    rib_body.edges("|Z")
    .chamfer(chamfer_size)
)

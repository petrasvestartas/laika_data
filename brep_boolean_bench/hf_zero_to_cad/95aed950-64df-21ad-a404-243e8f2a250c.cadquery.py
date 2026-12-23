import cadquery as cq

# Primary dimensions
plate_length = 80.0
plate_width = 40.0
plate_thickness = 6.0
corner_chamfer = 2.0
edge_chamfer = 1.0

# Pocket parameters
pocket_length = 30.0
pocket_width = 20.0
pocket_fillet = 5.0

# Mounting hole parameters
mount_hole_diameter = 4.0
mount_hole_offset = 10.0

# Rib parameters
rib_height = 2.0
rib_width = 8.0
rib_y_margin = 5.0
rib_fillet = 0.5

# Link slot parameters (for connecting to another link)
slot_length = 15.0
slot_width = 4.0
slot_edge_offset = 5.0

# Center boss (reinforcement) parameters
boss_radius = 5.0
boss_height = 2.0

# Base plate with outer chamfers
result = (
    cq.Workplane("XY")
    .box(plate_length, plate_width, plate_thickness, centered=(True, True, True))
    .edges("|Z")
    .chamfer(corner_chamfer)
)

# Pocket solid with fillet on its vertical perimeter edges
pocket = (
    cq.Workplane("XY")
    .rect(pocket_length, pocket_width)
    .extrude(plate_thickness)
    .edges("|Z")
    .fillet(pocket_fillet)
)

# Subtract pocket from plate
result = result.cut(pocket)

# Add a rectangular slot on the top face near the positive Y edge for linking
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, plate_width / 2 - slot_edge_offset)
    .rect(slot_length, slot_width)
    .cutBlind(-plate_thickness)
)

# Mounting holes at four corners (through thickness)
hole_positions = [
    (+plate_length / 2 - mount_hole_offset, +plate_width / 2 - mount_hole_offset),
    (+plate_length / 2 - mount_hole_offset, -plate_width / 2 + mount_hole_offset),
    (-plate_length / 2 + mount_hole_offset, +plate_width / 2 - mount_hole_offset),
    (-plate_length / 2 + mount_hole_offset, -plate_width / 2 + mount_hole_offset),
]
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_diameter)
)

# Stiffening ribs on top surface (two ribs opposite sides)
rib_y_offsets = [
    plate_width / 2 - rib_width / 2 - rib_y_margin,
    -(plate_width / 2 - rib_width / 2 - rib_y_margin),
]
for y_off in rib_y_offsets:
    result = (
        result
        .faces(">Z")
        .workplane()
        .center(0, y_off)
        .rect(rib_width, plate_length)
        .extrude(rib_height)
        .edges("|Z")
        .fillet(rib_fillet)
    )

# Center boss on top of plate for reinforcement
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .circle(boss_radius)
    .extrude(boss_height)
)

# Additional chamfer on top outer edges for safety
result = result.edges(">>Z").chamfer(edge_chamfer)

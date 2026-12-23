import cadquery as cq

# Parameters
block_length = 80.0
block_width = 50.0
block_height = 30.0
bore_diameter = 20.0
fillet_radius = 2.0
chamfer_distance = 0.5
wall_thickness = 5.0
slot_width = 8.0
slot_length = 30.0
slot_offset_x = block_width/2 - wall_thickness - slot_width/2
mount_hole_diameter = 6.0
mount_hole_offset = 12.0
rib_width = 12.0
rib_length = 20.0
rib_height = 5.0

# Base block extrusion
result = (
    cq.Workplane("XY")
    .rect(block_width, block_length)
    .extrude(block_height)
)

# Central bearing bore with entrance fillet
result = (
    result.faces(">Z")
    .workplane()
    .hole(bore_diameter)
    .edges(">Z")
    .fillet(fillet_radius)
)

# Side key slots (cut through the full thickness)
for x_offset in (slot_offset_x, -slot_offset_x):
    result = (
        result.faces(">Z")
        .workplane()
        .center(x_offset, 0)
        .rect(slot_width, slot_length)
        .cutBlind(-block_height)
    )

# Corner mounting holes (through)
for x_sign in (1, -1):
    for y_sign in (1, -1):
        result = (
            result.faces(">Z")
            .workplane()
            .center(x_sign * (block_width/2 - mount_hole_offset), y_sign * (block_length/2 - mount_hole_offset))
            .hole(mount_hole_diameter)
        )

# Chamfer bottom outer edges for safety
result = result.faces("<Z").edges().chamfer(chamfer_distance)

# Reinforcing rib on the bottom face, centered
result = (
    result.faces("<Z")
    .workplane()
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)

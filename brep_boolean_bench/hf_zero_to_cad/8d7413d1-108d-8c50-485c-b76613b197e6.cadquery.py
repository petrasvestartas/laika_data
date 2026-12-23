import cadquery as cq

# Parameters
block_length = 80.0
block_width = 30.0
block_height = 12.0
wall_thickness = 4.0
central_pocket_length = 40.0
central_pocket_width = 18.0
hole_diameter = 6.0
hole_spacing = 20.0
tap_depth = block_height - wall_thickness
chamfer_size = 1.0
rib_height = 3.0
rib_thickness = 2.0
rib_spacing = 10.0
mount_slot_length = 12.0
mount_slot_diameter = 8.0
mount_slot_offset_y = -block_width / 4.0
label_width = 20.0
label_height = 5.0
label_depth = 0.5
label_center_x = block_length / 2 - label_width / 2 - 5.0
label_center_y = block_width / 2 - label_height / 2 - 5.0

# Base block with integrated mounting slot (composite 2D profile)
base = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .pushPoints([(0, mount_slot_offset_y)])
    .slot2D(mount_slot_length, mount_slot_diameter)
    .extrude(block_height)
)

# Central pocket cut (blind pocket)
central_pocket = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(central_pocket_length, central_pocket_width)
    .extrude(block_height - wall_thickness)
)
result = base.cut(central_pocket)

# Three tapped holes aligned on the block's mid‑plane
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints([(-hole_spacing, 0), (0, 0), (hole_spacing, 0)])
    .hole(hole_diameter, depth=tap_depth)
)

# Chamfer on all vertical edges for safety
result = result.edges("|Z").chamfer(chamfer_size)

# Reinforcement ribs spanning the pocket width on top surface
ribs = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=block_height)
    .pushPoints([(-rib_spacing, 0), (rib_spacing, 0)])
    .rect(rib_thickness, central_pocket_width)
    .extrude(rib_height)
)
result = result.union(ribs)

# Counterbore in mounting slot for a recessed fastener head (top surface)
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, mount_slot_offset_y)
    .hole(mount_slot_diameter, depth=wall_thickness / 2)
)

# Simple rectangular label pocket on top surface for identification
result = (
    result
    .faces(">Z")
    .workplane()
    .center(label_center_x, label_center_y)
    .rect(label_width, label_height)
    .cutBlind(-label_depth)
)

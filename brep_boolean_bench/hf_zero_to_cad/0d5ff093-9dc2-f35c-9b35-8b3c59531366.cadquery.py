import cadquery as cq

# Parameters
block_length = 80.0
block_width = 40.0
block_height = 15.0
wall_thickness = 4.0
passage_diameter = 12.0
slot_width = 10.0
slot_height = 12.0
chamfer_distance = 2.0
mount_hole_diameter = 5.0
mount_hole_spacing = 30.0
rib_length = 30.0
rib_thick = 6.0
rib_height = 3.0
rib_offset = 20.0
pocket_length = 40.0
pocket_width = 20.0
pocket_depth = 4.0

# Base block
base = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Central passage through top face
central = (
    base
    .faces(">Z").workplane()
    .hole(passage_diameter)
)

# Side slots on +Y face
slots_y_plus = (
    central
    .faces(">Y").workplane()
    .center(0, 0)
    .rect(slot_width, slot_height)
    .cutBlind(-block_width)
)

# Side slots on -Y face
slots = (
    slots_y_plus
    .faces("<Y").workplane()
    .center(0, 0)
    .rect(slot_width, slot_height)
    .cutBlind(-block_width)
)

# Mounting holes on top face
mount_positions = [(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)]
mounted = (
    slots
    .faces(">Z").workplane()
    .pushPoints(mount_positions)
    .hole(mount_hole_diameter)
)

# Dual top ribs for stiffness
ribs = (
    mounted
    .faces(">Z").workplane()
    .center(-rib_offset, 0)
    .rect(rib_length, rib_thick)
    .extrude(rib_height)
    .faces(">Z").workplane()
    .center(rib_offset, 0)
    .rect(rib_length, rib_thick)
    .extrude(rib_height)
)

# Internal pocket on top surface for weight reduction
pocket = (
    ribs
    .faces(">Z").workplane()
    .center(0, 0)
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
)

# Chamfer rear face (-X direction)
result = (
    pocket
    .faces("<X").edges()
    .chamfer(chamfer_distance)
)

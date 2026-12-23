import cadquery as cq
BS = cq.selectors.BoxSelector

# Parameters
block_length = 80.0
block_width = 50.0
block_height = 30.0
channel_width = 12.0
channel_depth = 20.0
arc_height = 8.0
fillet_radius = 2.0
margin = 5.0
mount_hole_dia = 6.0
mount_hole_edge = 8.0
vent_slot_length = 30.0
vent_slot_width = 10.0
vent_slot_depth = block_width

# Base block
base = cq.Workplane("XY").box(block_length, block_width, block_height, centered=True)

# Sprue bypass channel sketch on top face
channel = (
    base
    .faces(">Z")
    .workplane()
    .moveTo(-block_length/2 + margin, 0)
    .line(0, channel_width)
    .line(block_length/2 - margin*2, 0)
    .threePointArc((0, channel_width + arc_height), (block_length/2 - margin, 0))
    .line(-block_length/2 + margin*2, 0)
    .close()
    .cutBlind(-channel_depth)
)

# Fillet interior edges of the channel using a tighter box selector
edge_selector = BS(
    (-block_length/2 + margin, 0, block_height - channel_depth - 0.01),
    (block_length/2 - margin, channel_width, block_height + 0.01)
)
channel_fillet = channel.edges(edge_selector).fillet(fillet_radius)

# Vent slot on +X face, cut through the full width
vented = (
    channel_fillet
    .faces(">X")
    .workplane(centerOption="CenterOfMass")
    .rect(vent_slot_length, vent_slot_width)
    .cutBlind(-vent_slot_depth)
)

# Mounting holes at four corners on bottom face
px = block_length/2 - mount_hole_edge - mount_hole_dia/2
py = block_width/2 - mount_hole_edge - mount_hole_dia/2
result = (
    vented
    .faces("<Z")
    .workplane()
    .pushPoints([
        (px, py),
        (-px, py),
        (-px, -py),
        (px, -py)
    ])
    .hole(mount_hole_dia)
)

import cadquery as cq

# Parameters
block_length = 80.0
block_width = 60.0
block_height = 20.0
mount_hole_diameter = 6.0
mount_hole_offset = 10.0
rib_radius = 15.0
rib_height = 10.0
rib_fillet_radius = 2.0
blind_hole_diameter = 12.0
blind_hole_depth = block_height - 2.0
block_edge_fillet = 1.0
side_slot_length = 30.0
side_slot_width = 10.0
side_slot_offset = 5.0
chamfer_distance = 1.0

# Base block with mounting holes
base_sketch = (
    cq.Sketch()
    .rect(block_length, block_width)
    .push([(-block_length/2 + mount_hole_offset, -block_width/2 + mount_hole_offset),
           ( block_length/2 - mount_hole_offset, -block_width/2 + mount_hole_offset),
           (-block_length/2 + mount_hole_offset,  block_width/2 - mount_hole_offset),
           ( block_length/2 - mount_hole_offset,  block_width/2 - mount_hole_offset)])
    .circle(mount_hole_diameter/2)
)

result = (
    cq.Workplane('XY')
    .placeSketch(base_sketch)
    .extrude(block_height)
    .edges().fillet(block_edge_fillet)
)

# Add central rib with fillet
result = (
    result
    .faces('>Z')
    .workplane()
    .circle(rib_radius)
    .extrude(rib_height)
    .edges("<<Z or >>Z")
    .fillet(rib_fillet_radius)
)

# Blind tapped hole (central)
result = (
    result
    .faces('>Z')
    .workplane()
    .hole(blind_hole_diameter, depth=blind_hole_depth)
)

# Side slot on +X face
result = (
    result
    .faces('>X')
    .workplane()
    .center(side_slot_offset, 0)
    .rect(side_slot_length, side_slot_width)
    .cutBlind(-block_height/2)
)

# Chamfer on top edges of rib and block
result = (
    result
    .edges('>Z')
    .chamfer(chamfer_distance)
)

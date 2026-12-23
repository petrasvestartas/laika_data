import cadquery as cq

block_length = 80.0
block_width = 60.0
block_height = 30.0
hex_pocket_diam = 24.0
hex_pocket_depth = 8.0
through_hole_diam = 12.0
fillet_radius = 2.0
corner_fillet = 3.0
mount_hole_diam = 6.0
mount_hole_offset = 10.0
rib_thickness = 5.0
rib_height = 12.0

hex_radius = hex_pocket_diam / 1.732

result = (
    cq.Workplane('XY')
    .box(block_length, block_width, block_height)
    .edges('<Z or >Z')
    .fillet(corner_fillet)
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .polygon(6, hex_radius)
    .cutBlind(hex_pocket_depth)
    .faces('<Z')
    .workplane()
    .hole(through_hole_diam)
    .faces('>Y')
    .workplane()
    .rect(rib_thickness, rib_height)
    .extrude(rib_thickness, combine=True)
    .faces('<Y')
    .workplane()
    .rect(rib_thickness, rib_height)
    .extrude(-rib_thickness, combine=True)
    .faces('>X')
    .workplane()
    .pushPoints([
        (-block_length/2 + mount_hole_offset, -block_width/2 + mount_hole_offset),
        (-block_length/2 + mount_hole_offset, block_width/2 - mount_hole_offset),
        (block_length/2 - mount_hole_offset, -block_width/2 + mount_hole_offset),
        (block_length/2 - mount_hole_offset, block_width/2 - mount_hole_offset)
    ])
    .hole(mount_hole_diam)
    .faces('>Z')
    .edges()
    .chamfer(0.5)
)

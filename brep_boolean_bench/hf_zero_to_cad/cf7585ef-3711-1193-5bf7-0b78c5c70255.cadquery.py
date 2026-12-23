import cadquery as cq
corner_leg_length = 80
leg_width = 30
thickness = 10
fillet_radius = 5
chamfer_distance = 1
mount_hole_diameter = 5
mount_hole_offset = 12
keyway_width = 8
keyway_length = 40
keyway_depth = 6
base = (
    cq.Workplane('XY')
    .rect(corner_leg_length, corner_leg_length)
    .extrude(thickness)
)
cut_square_size = corner_leg_length - leg_width
l_shape = (
    base
    .faces('>Z')
    .workplane()
    .center(-corner_leg_length/2 + cut_square_size/2, -corner_leg_length/2 + cut_square_size/2)
    .rect(cut_square_size, cut_square_size)
    .cutBlind(-thickness)
)
# fillet vertical edges first
l_shape = (
    l_shape
    .edges('|Z')
    .fillet(fillet_radius)
)
# chamfer top horizontal edges
l_shape = (
    l_shape
    .edges('>Z')
    .chamfer(chamfer_distance)
)
hole_positions = [
    (mount_hole_offset, leg_width/2),
    (corner_leg_length - mount_hole_offset, leg_width/2),
    (leg_width/2, mount_hole_offset),
    (leg_width/2, corner_leg_length - mount_hole_offset)
]
l_shape = (
    l_shape
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_diameter)
)
l_shape = (
    l_shape
    .faces('>Z')
    .workplane()
    .center(leg_width/2, leg_width/2)
    .rect(keyway_width, keyway_length)
    .cutBlind(-keyway_depth)
)
result = l_shape
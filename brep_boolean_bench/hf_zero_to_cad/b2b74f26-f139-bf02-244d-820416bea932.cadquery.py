import cadquery as cq
leaf_length = 80
leaf_width = 30
leaf_thickness = 10
knuckle_diameter = 15
knuckle_length = 30
pin_hole_diameter = 5
logo_width = 20
logo_height = 10
logo_depth = 2
mount_hole_diameter = 3
mount_hole_offset = 5
edge_chamfer = 1
result = (
    cq.Workplane("XY")
    .rect(leaf_length, leaf_width)
    .extrude(leaf_thickness)
)
result = (
    result
    .faces(">X")
    .workplane()
    .center(0, leaf_thickness/2)
    .circle(knuckle_diameter/2)
    .extrude(knuckle_length)
)
result = (
    result
    .faces(">X")
    .workplane()
    .center(0, leaf_thickness/2)
    .circle(pin_hole_diameter/2)
    .cutThruAll()
)
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, leaf_width/4)
    .rect(logo_width, logo_height)
    .cutBlind(-logo_depth)
)
mount_hole_points = [
    (-leaf_length/2 + mount_hole_offset, leaf_width/2 - mount_hole_offset),
    (-leaf_length/2 + mount_hole_offset, -leaf_width/2 + mount_hole_offset),
    (leaf_length/2 - mount_hole_offset, leaf_width/2 - mount_hole_offset),
    (leaf_length/2 - mount_hole_offset, -leaf_width/2 + mount_hole_offset)
]
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(mount_hole_points)
    .hole(mount_hole_diameter)
)
result = (
    result
    .edges("|Z and (<X or >X)")
    .chamfer(edge_chamfer)
)

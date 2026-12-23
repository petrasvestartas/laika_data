import cadquery as cq

cover_width = 80
cover_height = 50
thickness = 4
corner_chamfer = 1
hole_size = 4
hole_spacing = 10
margin = 6
latch_length = 20
latch_depth = 2
mount_hole_dia = 5
mount_hole_offset = 8

result = (
    cq.Workplane("XY")
    .rect(cover_width, cover_height)
    .extrude(thickness)
)

result = result.edges().chamfer(corner_chamfer)

num_x = int((cover_width - 2 * margin) // hole_spacing)
num_y = int((cover_height - 2 * margin) // hole_spacing)

for i in range(num_x):
    for j in range(num_y):
        x = -cover_width / 2 + margin + i * hole_spacing + hole_spacing / 2
        y = -cover_height / 2 + margin + j * hole_spacing + hole_spacing / 2
        result = (
            result.faces(">Z")
            .workplane(centerOption="CenterOfMass")
            .pushPoints([(x, y)])
            .rect(hole_size, hole_size)
            .cutBlind(-thickness)
        )

result = (
    result.faces(">Y")
    .workplane(centerOption="CenterOfMass")
    .rect(latch_length, latch_depth)
    .cutBlind(-thickness / 2)
)

mount_positions = [
    (-cover_width / 2 + mount_hole_offset, -cover_height / 2 + mount_hole_offset),
    (cover_width / 2 - mount_hole_offset, -cover_height / 2 + mount_hole_offset),
    (cover_width / 2 - mount_hole_offset, cover_height / 2 - mount_hole_offset),
    (-cover_width / 2 + mount_hole_offset, cover_height / 2 - mount_hole_offset)
]
for pos in mount_positions:
    result = (
        result.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([pos])
        .hole(mount_hole_dia)
    )

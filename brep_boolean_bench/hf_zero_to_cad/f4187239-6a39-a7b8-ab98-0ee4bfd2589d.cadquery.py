import cadquery as cq

# dimensions
outer_length = 80.0
outer_width = 50.0
outer_height = 30.0
wall_thickness = 2.0
bottom_thickness = 4.0
socket_length = 40.0
socket_width = 30.0
socket_depth = 6.0
vent_width = 5.0
vent_length = 20.0
mount_hole_diameter = 3.0
mount_hole_offset = 10.0
chamfer_distance = 1.0

result = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, outer_height, centered=(True, True, False))
    .shell(-wall_thickness)
    .faces("<Z")
    .box(
        outer_length - 2 * wall_thickness,
        outer_width - 2 * wall_thickness,
        bottom_thickness,
        centered=(True, True, False),
        combine=True,
    )
    .faces(">Z")
    .workplane()
    .rect(socket_length, socket_width)
    .cutBlind(-socket_depth)
    .faces(">Y")
    .workplane()
    .rect(vent_width, vent_length)
    .cutThruAll()
    .faces(">Y")
    .edges()
    .chamfer(chamfer_distance)
    .faces("<X")
    .workplane()
    .pushPoints([
        (mount_hole_offset, outer_height / 2 - mount_hole_offset),
        (mount_hole_offset, -outer_height / 2 + mount_hole_offset),
    ])
    .hole(mount_hole_diameter)
    .faces(">X")
    .workplane()
    .pushPoints([
        (-mount_hole_offset, outer_height / 2 - mount_hole_offset),
        (-mount_hole_offset, -outer_height / 2 + mount_hole_offset),
    ])
    .hole(mount_hole_diameter)
)

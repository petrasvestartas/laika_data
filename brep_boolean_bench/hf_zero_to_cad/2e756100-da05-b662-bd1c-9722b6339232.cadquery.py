import cadquery as cq

plate_length = 80.0
plate_width = 50.0
plate_thickness = 8.0
relief_depth = 4.0
chamfer_size = 1.0
socket_diameter = 5.0
socket_depth = plate_thickness
socket_x = 0.0
socket_y = 0.0
mount_hole_diameter = 4.0
mount_offset = 5.0
mount_points = [
    (-plate_length/2 + mount_offset, -plate_width/2 + mount_offset),
    (plate_length/2 - mount_offset, -plate_width/2 + mount_offset),
    (plate_length/2 - mount_offset, plate_width/2 - mount_offset),
    (-plate_length/2 + mount_offset, plate_width/2 - mount_offset)
]

plate = cq.Workplane("XY").box(plate_length, plate_width, plate_thickness, centered=(True, True, False))

relief = (
    plate.faces(">Z").workplane()
    .moveTo(-plate_length/2, 0)
    .lineTo(-plate_length/2, relief_depth)
    .spline([
        (-plate_length/2 + plate_length*0.25, relief_depth*1.2),
        (-plate_length/2 + plate_length*0.5, relief_depth*0.8),
        (-plate_length/2 + plate_length*0.75, relief_depth*1.0),
        (plate_length/2, relief_depth)
    ])
    .lineTo(plate_length/2, 0)
    .close()
    .cutBlind(relief_depth)
)

socketed = (
    relief
    .faces(">Z")
    .first()
    .workplane()
    .center(socket_x, socket_y)
    .hole(socket_diameter, depth=socket_depth)
)

mounted = (
    socketed
    .faces(">Z")
    .first()
    .workplane()
    .pushPoints(mount_points)
    .hole(mount_hole_diameter)
)

result = mounted.edges("|Z").chamfer(chamfer_size)

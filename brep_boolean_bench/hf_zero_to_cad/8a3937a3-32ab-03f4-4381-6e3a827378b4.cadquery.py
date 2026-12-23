import cadquery as cq

plate_width = 80.0
plate_depth = 60.0
plate_thickness = 5.0
socket_width = 30.0
socket_depth = 20.0
socket_height = plate_thickness
keyway_width = 10.0
keyway_depth = 40.0
chamfer_dist = 0.3

# Base plate
plate = (
    cq.Workplane('XY')
    .rect(plate_width, plate_depth)
    .extrude(plate_thickness)
)

# Socket pocket
socket = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(socket_width, socket_depth)
    .extrude(-socket_height)
)

# Keyway cutout positioned near right edge
keyway = (
    cq.Workplane('XY')
    .center( (plate_width/2 - keyway_width/2 - 5), 0)
    .rect(keyway_width, keyway_depth)
    .extrude(-plate_thickness)
)

# Combine and apply chamfer on top face edges (socket perimeter)
result = (
    plate
    .cut(socket)
    .cut(keyway)
    .faces('>Z')
    .edges()
    .chamfer(chamfer_dist)
)

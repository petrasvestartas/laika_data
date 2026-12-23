import cadquery as cq

# Parameters
shoulder_diameter = 40.0
shoulder_length = 20.0
handle_diameter = 30.0
handle_length = 60.0
total_length = shoulder_length + handle_length
rib_width = 10.0
rib_thickness = 6.0
rib_offset = 12.0
fillet_radius = 2.0
chamfer_distance = 1.0
hole_diameter = 8.0
slot_length = 15.0
slot_depth = 8.0
slot_width = 5.0

# Base shoulder cylinder
shoulder = (
    cq.Workplane('XY')
    .circle(shoulder_diameter / 2)
    .extrude(shoulder_length)
)
# Handle cylinder (stepped down)
handle = (
    cq.Workplane('XY')
    .circle(handle_diameter / 2)
    .extrude(handle_length)
    .translate((0, 0, shoulder_length))
)
# Union shoulder and handle, then fillet main stepped edges
body = shoulder.union(handle)
body = body.edges().fillet(fillet_radius)
# Create rib geometry and apply chamfer before merging
rib = (
    cq.Workplane('XY')
    .rect(rib_width, rib_thickness)
    .extrude(total_length)
)
rib = rib.edges().chamfer(chamfer_distance)
# Position ribs on both sides (ensure intersection with main body)
rib1 = rib.translate((0, rib_offset, 0))
rib2 = rib.translate((0, -rib_offset, 0))
body = body.union(rib1).union(rib2)
# Drilled aperture through handle region (centered on axis)
hole = (
    cq.Workplane('XY')
    .circle(hole_diameter / 2)
    .extrude(total_length)
)
body = body.cut(hole)
# Add a mounting slot on the front face of the shoulder
body = (
    body.faces('>Y')
    .workplane()
    .center(0, shoulder_length / 2)
    .rect(slot_length, slot_depth)
    .cutBlind(slot_width)
)
result = body
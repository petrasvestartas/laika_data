import cadquery as cq

jaw_length = 80.0
jaw_width = 30.0
jaw_thickness = 10.0
relief_angle = 45.0
relief_length = 30.0
insert_diameter = 10.0
insert_depth = 15.0
thread_pitch = 2.0
fillet_radius = 2.0
chamfer_distance = 1.5

result = (
    cq.Workplane('YZ')
    .rect(jaw_width, jaw_thickness)
    .extrude(jaw_length)
)

relief = (
    cq.Workplane('XZ')
    .polyline([
        (0, 0),
        (0, jaw_thickness),
        (relief_length, 0)
    ])
    .close()
    .extrude(jaw_width)
)
result = result.cut(relief)

result = result.edges("|Z and >X").fillet(fillet_radius)
result = result.faces("<X").edges().chamfer(chamfer_distance)

# Threaded insert hole from front face
result = (
    result.faces('<X')
    .workplane()
    .hole(insert_diameter, depth=insert_depth)
)

# Simple cylindrical representation of the insert (blind cylinder)
insert = (
    cq.Workplane('YZ')
    .center(0, 0)
    .circle(insert_diameter / 2)
    .extrude(insert_depth)
)
result = result.union(insert)

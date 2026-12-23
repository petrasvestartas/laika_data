import cadquery as cq

rail_length = 80
rail_radius = 10
groove_depth = 2
groove_width = 5
thread_length = 20
thread_minor_dia = 8
attachment_hole_dia = 6
chamfer_distance = 0.8
mount_hole_dia = 5
mount_hole_spacing = 30
mount_hole_offset_y = rail_length/2

base = (
    cq.Workplane('XZ')
    .circle(rail_radius)
    .extrude(rail_length)
)

groove = (
    cq.Workplane('YZ')
    .center(rail_radius - groove_depth/2, 0)
    .rect(rail_length - thread_length, groove_width)
    .extrude(groove_depth)
)

thread_hole = (
    cq.Workplane('XZ')
    .circle(thread_minor_dia/2)
    .extrude(thread_length)
    .translate((0, rail_length - thread_length, 0))
)

result = (
    base
    .cut(groove)
    .cut(thread_hole)
    .faces('>Y')
    .workplane()
    .hole(attachment_hole_dia)
    .faces('>X')
    .workplane()
    .pushPoints([(-mount_hole_spacing/2, mount_hole_offset_y), (mount_hole_spacing/2, mount_hole_offset_y)])
    .hole(mount_hole_dia)
    .edges('>Y')
    .chamfer(chamfer_distance)
)

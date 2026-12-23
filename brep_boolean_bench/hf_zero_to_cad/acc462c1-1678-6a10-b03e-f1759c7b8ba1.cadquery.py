import cadquery as cq
import math
outer_radius = 30
body_length = 80
shell_thickness = 3
step_height = 20
step_inner_radius = 20
port_diameter = 15
port_chamfer = 1
rib_count = 6
rib_thickness = 2
rib_height = step_height - 5
rib_clearance = 1
inner_radius = outer_radius - shell_thickness
outer_profile = (cq.Workplane('XY')
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, body_length)
    .lineTo(0, body_length)
    .lineTo(0, 0)
    .close()
    .revolve())
body_shell = outer_profile.shell(-shell_thickness)
step_cylinder = (cq.Workplane('XY')
    .center(0, 0)
    .circle(step_inner_radius)
    .extrude(step_height)
    .rotate((0, 0, 0), (1, 0, 0), 90)
    .translate((0, body_length - step_height, 0)))
body_with_step = body_shell.cut(step_cylinder)
port_cylinder = (cq.Workplane('XZ')
    .center(0, 0)
    .circle(port_diameter / 2)
    .extrude(body_length + 2 * shell_thickness))
body_with_port = body_with_step.cut(port_cylinder)
body_chamfered = (body_with_port
    .faces('>Y')
    .chamfer(port_chamfer)
    .faces('<Y')
    .chamfer(port_chamfer))
rib_start_y = body_length / 2 - rib_height / 2
result = body_chamfered
for i in range(rib_count):
    angle_deg = i * 360.0 / rib_count
    rib = (cq.Workplane('XZ')
        .center(inner_radius, 0)
        .circle(rib_thickness / 2)
        .extrude(rib_height)
        .translate((0, rib_start_y, 0))
        .rotate((0, 0, 0), (0, 1, 0), angle_deg))
    result = result.union(rib)

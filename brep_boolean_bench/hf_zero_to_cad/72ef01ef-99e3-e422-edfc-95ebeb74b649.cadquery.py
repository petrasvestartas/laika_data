import cadquery as cq
from types import SimpleNamespace as Measures

outer_radius = 30.0
inner_radius = 20.0
socket_height = 50.0
base_fillet = 5.0
rib_thickness = 2.0
rib_height = 10.0
rib_position = 15.0

outer_profile = (
    cq.Workplane('XZ')
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, socket_height)
    .lineTo(inner_radius + rib_thickness, socket_height)
    .lineTo(inner_radius + rib_thickness, rib_position + rib_height)
    .lineTo(inner_radius, rib_position + rib_height)
    .lineTo(inner_radius, rib_position)
    .lineTo(inner_radius, 0)
    .radiusArc((inner_radius + base_fillet, base_fillet), base_fillet)
    .close()
    .revolve()
)

inner_cavity = (
    cq.Workplane('XY')
    .circle(inner_radius - 0.1)
    .extrude(socket_height)
)

socket_body = outer_profile.cut(inner_cavity)

rib = (
    cq.Workplane('XY')
    .circle(inner_radius + rib_thickness)
    .extrude(rib_height)
    .translate((0, 0, rib_position))
)

result = socket_body.union(rib)

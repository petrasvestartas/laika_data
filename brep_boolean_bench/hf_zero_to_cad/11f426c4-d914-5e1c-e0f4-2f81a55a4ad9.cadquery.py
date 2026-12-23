import cadquery as cq

# Parameters
body_outer_radius = 30
body_inner_radius = 25
body_height = 60
flange_outer_radius = 40
flange_height = 10
flange_thickness = 5
keyway_width = 12
keyway_depth = 4
keyway_length = 30
vent_diameter = 8
vent_offset_radius = 35
vent_height = body_height + flange_height + flange_thickness/2

profile = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .lineTo(body_outer_radius, 0)
    .lineTo(body_outer_radius, body_height)
    .lineTo(flange_outer_radius, body_height + flange_height)
    .lineTo(flange_outer_radius, body_height + flange_height + flange_thickness)
    .lineTo(0, body_height + flange_height + flange_thickness)
    .close()
)

valve_body = profile.revolve(360)

inner_bore = (
    cq.Workplane('XY')
    .cylinder(body_height + flange_height + flange_thickness, body_inner_radius)
)
valve_body = valve_body.cut(inner_bore)

keyway = (
    cq.Workplane('XY')
    .workplane(offset=body_height/2)
    .center(body_outer_radius - keyway_depth/2, 0)
    .box(keyway_depth, keyway_width, keyway_length, centered=True)
)
valve_body = valve_body.cut(keyway)

vent = (
    cq.Workplane('XY')
    .workplane(offset=vent_height)
    .center(vent_offset_radius, 0)
    .cylinder(flange_thickness + 2, vent_diameter/2, centered=True)
)
valve_body = valve_body.cut(vent)

result = valve_body
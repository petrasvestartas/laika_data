import cadquery as cq

outer_radius = 30.0
shell_thickness = 2.0
cavity_radius = outer_radius - shell_thickness
base_height = 5.0
knob_height = 40.0
grip_height = 8.0
grip_radius = 35.0
shaft_hole_radius = 6.0
vent_width = 5.0
vent_height = 20.0
chamfer_dist = 0.8

profile_points = [
    (cavity_radius, 0),
    (cavity_radius, base_height),
    (outer_radius, base_height),
    (outer_radius, knob_height - grip_height),
    (grip_radius, knob_height - grip_height),
    (grip_radius, knob_height),
    (cavity_radius, knob_height)
]

outer_knob = (
    cq.Workplane("XZ")
    .polyline(profile_points)
    .close()
    .revolve()
)

cavity_cut = (
    cq.Workplane("XY")
    .circle(cavity_radius)
    .extrude(knob_height)
)

shaft_hole = (
    cq.Workplane("XY")
    .circle(shaft_hole_radius)
    .extrude(knob_height)
)

vent_cut = (
    cq.Workplane("YZ", origin=(outer_radius, 0, knob_height/2))
    .rect(vent_width, vent_height)
    .extrude(-2 * outer_radius)
)

result = outer_knob.cut(cavity_cut).cut(shaft_hole).cut(vent_cut)

result = result.faces(">Z").edges().chamfer(chamfer_dist)

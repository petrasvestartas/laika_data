import cadquery as cq
body_height = 80.0
outer_radius_body = 30.0
flange_thickness = 10.0
flange_outer_radius = 45.0
inlet_radius = 10.0
outlet_radius = 7.5
taper_length = 30.0
vent_hole_diameter = 5.0
vent_hole_pattern_height = 50.0
vent_hole_pattern_radius = outer_radius_body - 5.0
vent_hole_count = 12
mount_hole_diameter = 4.0
mount_hole_radius = flange_outer_radius - 12.0
mount_hole_count = 4
chamfer_size = 1.0
outer_profile = (
    cq.Workplane('XZ')
    .lineTo(flange_outer_radius, 0)
    .lineTo(flange_outer_radius, flange_thickness)
    .lineTo(outer_radius_body, flange_thickness)
    .lineTo(outer_radius_body, body_height)
    .lineTo(0, body_height)
    .close()
)
outer_body = outer_profile.revolve()
inner_profile = (
    cq.Workplane('XZ')
    .lineTo(inlet_radius, 0)
    .lineTo(inlet_radius, taper_length)
    .lineTo(outlet_radius, taper_length)
    .lineTo(outlet_radius, body_height)
    .lineTo(0, body_height)
    .close()
)
inner_cavity = inner_profile.revolve()
result = outer_body.cut(inner_cavity)
result = result.workplane(offset=vent_hole_pattern_height).rarray(vent_hole_pattern_radius, 0, vent_hole_count, 1).hole(vent_hole_diameter)
result = result.workplane(offset=flange_thickness/2).rarray(mount_hole_radius, 0, mount_hole_count, 1).hole(mount_hole_diameter)
result = result.edges('>Z').chamfer(chamfer_size)

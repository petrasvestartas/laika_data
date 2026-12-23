import cadquery as cq
body_length=80.0
outer_radius=30.0
flange_extra=5.0
flange_half_length=8.0
wall_thickness=5.0
inner_radius=outer_radius-wall_thickness
profile = (
    cq.Workplane('XZ')
    .moveTo(inner_radius, -body_length/2)
    .lineTo(outer_radius, -body_length/2)
    .lineTo(outer_radius, -flange_half_length)
    .lineTo(outer_radius+flange_extra, -flange_half_length)
    .lineTo(outer_radius+flange_extra, flange_half_length)
    .lineTo(outer_radius, flange_half_length)
    .lineTo(outer_radius, body_length/2)
    .lineTo(inner_radius, body_length/2)
    .close()
)
result = profile.revolve()

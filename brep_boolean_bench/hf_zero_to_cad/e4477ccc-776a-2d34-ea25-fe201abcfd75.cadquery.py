import cadquery as cq

outer_radius = 40.0
cap_height = 20.0
lip_thickness = 3.0
lip_height = 2.0
wall_thickness = 2.0
vent_width = 10.0
vent_depth = 5.0
chamfer_size = 0.5

profile = (cq.Workplane('XZ')
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, cap_height - lip_height)
    .lineTo(outer_radius + lip_thickness, cap_height - lip_height)
    .lineTo(outer_radius + lip_thickness, cap_height)
    .lineTo(0, cap_height)
    .close())

cap = profile.revolve()

inner_cyl = (cq.Workplane('XY')
    .circle(outer_radius - wall_thickness)
    .extrude(cap_height - lip_height))

cap_hollow = cap.cut(inner_cyl)

cap_chamfered = cap_hollow.faces('>Z').edges().chamfer(chamfer_size)

vent_box = (cq.Workplane('XY')
    .center(outer_radius - vent_depth/2, 0)
    .box(vent_depth, vent_width, cap_height, centered=(True, True, False)))

result = cap_chamfered.cut(vent_box)

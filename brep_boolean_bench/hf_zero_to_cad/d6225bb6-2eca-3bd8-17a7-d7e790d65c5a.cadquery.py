import cadquery as cq

outer_diameter = 80.0
hub_diameter = 30.0
step1_diameter = 45.0
step2_diameter = 60.0
hub_height = 12.0
step1_height = 4.0
step2_height = 4.0
rim_height = 5.0
sensor_hole_dia = 6.0
sensor_hole_depth = 8.0
chamfer_size = 0.8
groove_dia = 22.0
groove_depth = 1.5

hub_radius = hub_diameter / 2.0
step1_radius = step1_diameter / 2.0
step2_radius = step2_diameter / 2.0
rim_outer_radius = outer_diameter / 2.0

total_height = hub_height + step1_height + step2_height + rim_height

profile = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .lineTo(0, hub_height)
    .lineTo(hub_radius, hub_height)
    .lineTo(step1_radius, hub_height + step1_height)
    .lineTo(step2_radius, hub_height + step1_height + step2_height)
    .lineTo(rim_outer_radius, total_height)
    .close()
)

pulley = profile.revolve()

pulley = pulley.workplane().center(0, 0).hole(sensor_hole_dia, sensor_hole_depth)

pocket = (
    cq.Workplane('XY')
    .center(0, 0)
    .workplane(offset=total_height)
    .circle(groove_dia / 2.0)
    .extrude(-groove_depth)
)

pulley = pulley.cut(pocket)

pulley = pulley.faces('>Z').edges().chamfer(chamfer_size)

result = pulley

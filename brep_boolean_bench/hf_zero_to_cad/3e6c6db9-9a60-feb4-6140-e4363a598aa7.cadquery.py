import cadquery as cq

outer_radius = 18.0
inner_radius = 12.0
knob_height = 25.0
shaft_length = 30.0
groove_width = 4.0
groove_depth = 2.0
cable_boss_radius = 6.0
cable_boss_height = 4.0
cable_hole_diameter = 2.0
chamfer_distance = 1.0

base_knob = (
    cq.Workplane('XY')
    .circle(outer_radius)
    .extrude(knob_height)
)

groove = (
    cq.Workplane('XZ')
    .center(0, knob_height / 2)
    .rect(groove_width, knob_height)
    .extrude(groove_depth)
    .translate((outer_radius, 0, 0))
)

knob_grooved = base_knob.cut(groove)

shaft = (
    cq.Workplane('XY')
    .circle(inner_radius)
    .extrude(shaft_length)
    .translate((0, 0, knob_height))
)

result = knob_grooved.union(shaft)

boss = (
    cq.Workplane('XY')
    .center(outer_radius - cable_boss_radius, 0)
    .circle(cable_boss_radius)
    .extrude(cable_boss_height)
    .hole(cable_hole_diameter)
    .translate((0, 0, knob_height / 2 - cable_boss_height / 2))
)

result = result.union(boss)

result = result.faces('>Z').edges().chamfer(chamfer_distance)

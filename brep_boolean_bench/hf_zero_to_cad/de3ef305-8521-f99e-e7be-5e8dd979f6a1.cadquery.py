import cadquery as cq
outer_radius = 40.0
inner_radius = 20.0
thickness = 5.0
slot_width = 5.0
slot_length = 30.0
chamfer_distance = 1.0
ring = cq.Workplane('XY').circle(outer_radius).extrude(thickness)
inner_profile = (
    cq.Workplane('XY')
    .moveTo(inner_radius, -inner_radius)
    .lineTo(-inner_radius, -inner_radius)
    .threePointArc((0, inner_radius), (inner_radius, -inner_radius))
    .close()
    .extrude(thickness)
)
ring = ring.cut(inner_profile)
slot = (
    cq.Workplane('XY')
    .center(outer_radius - slot_length/2, 0)
    .rect(slot_length, slot_width)
    .extrude(thickness)
)
ring = ring.cut(slot)
ring = ring.edges('|Z').chamfer(chamfer_distance)
result = ring
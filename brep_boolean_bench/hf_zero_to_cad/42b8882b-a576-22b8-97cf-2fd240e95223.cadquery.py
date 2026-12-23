import cadquery as cq

nut_side = 30.0
nut_thickness = 10.0
hole_diameter = 8.0
slot_width = 5.0
slot_length = 20.0
chamfer_distance = 1.0
corner_radius = 4.0

base = (
    cq.Workplane("XY")
    .moveTo(-nut_side/2 + corner_radius, -nut_side/2)
    .lineTo(nut_side/2 - corner_radius, -nut_side/2)
    .radiusArc((nut_side/2, -nut_side/2 + corner_radius), corner_radius)
    .lineTo(nut_side/2, nut_side/2 - corner_radius)
    .radiusArc((nut_side/2 - corner_radius, nut_side/2), corner_radius)
    .lineTo(-nut_side/2 + corner_radius, nut_side/2)
    .radiusArc((-nut_side/2, nut_side/2 - corner_radius), corner_radius)
    .lineTo(-nut_side/2, -nut_side/2 + corner_radius)
    .radiusArc((-nut_side/2 + corner_radius, -nut_side/2), corner_radius)
    .close()
    .extrude(nut_thickness)
)

with_hole = (
    base.faces(">Z").workplane()
    .hole(hole_diameter)
)

with_slot = (
    with_hole.faces("<Z").workplane(offset=nut_thickness/2)
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-nut_thickness/2)
)

result = (
    with_slot.faces(">Z").edges()
    .chamfer(chamfer_distance)
)

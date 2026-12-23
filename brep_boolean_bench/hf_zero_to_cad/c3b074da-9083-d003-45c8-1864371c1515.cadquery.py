import cadquery as cq

body_length = 80.0
body_width = 30.0
body_thickness = 12.0
slot_width = 6.0
slot_length = 40.0
slot_depth = 5.0
hole_diameter = 4.0
hole_spacing_x = 20.0
hole_spacing_y = 12.0
edge_fillet = 2.0

base = (
    cq.Workplane("XY")
    .rect(body_width, body_thickness)
    .extrude(body_length)
)

with_slot = (
    base.faces(">Y")
    .workplane()
    .rect(slot_width, slot_length)
    .cutBlind(-slot_depth)
)

with_holes = (
    with_slot.faces(">Z")
    .workplane()
    .rarray(hole_spacing_x, hole_spacing_y, 3, 2)
    .hole(hole_diameter)
)

result = (
    with_holes.faces(">Z")
    .edges("|X")
    .fillet(edge_fillet)
    .edges("|Y")
    .fillet(edge_fillet)
)

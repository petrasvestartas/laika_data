import cadquery as cq

leaf_length = 80.0
leaf_width = 30.0
leaf_thickness = 8.0
rib_height = 2.0
rib_width = 10.0
rib_margin = 5.0
slot_length = 20.0
slot_width = 6.0
slot_depth = 4.0
slot_spacing = 10.0
pin_hole_dia = 5.0
pin_hole_offset = 12.0
chamfer_size = 0.8

base = cq.Workplane("XY").rect(leaf_length, leaf_width).extrude(leaf_thickness)

rib = base.faces("<Z").workplane().center(0, 0).rect(rib_width, leaf_width - 2 * rib_margin).extrude(rib_height)

with_slots = (
    rib.faces(">Z").workplane()
    .pushPoints([
        (-leaf_length/2 + pin_hole_offset, leaf_width/2 - slot_spacing - slot_width/2),
        (-leaf_length/2 + pin_hole_offset, -leaf_width/2 + slot_spacing + slot_width/2),
        (leaf_length/2 - pin_hole_offset, leaf_width/2 - slot_spacing - slot_width/2),
        (leaf_length/2 - pin_hole_offset, -leaf_width/2 + slot_spacing + slot_width/2)
    ])
    .rect(slot_length, slot_width)
    .cutBlind(slot_depth)
)

with_holes = (
    with_slots.faces(">Z").workplane()
    .pushPoints([(-leaf_length/2 + pin_hole_offset, 0), (leaf_length/2 - pin_hole_offset, 0)])
    .hole(pin_hole_dia)
)

result = (
    with_holes.edges("|Z").chamfer(chamfer_size)
)

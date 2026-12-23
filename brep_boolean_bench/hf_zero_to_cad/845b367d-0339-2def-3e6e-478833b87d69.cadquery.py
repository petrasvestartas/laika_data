import cadquery as cq

jaw_length = 80.0
jaw_width = 30.0
jaw_thickness = 8.0
wall_thickness = 2.0
slot_length = 30.0
slot_width = 6.0
slot_offset = 10.0
rib_height = 4.0
rib_thickness = 3.0
rib_protrusion = 5.0
outer_fillet = 0.4

base = (
    cq.Workplane("XY")
    .box(jaw_length, jaw_width, jaw_thickness)
    .shell(-wall_thickness)
)

slot = (
    base
    .faces(">Y")
    .workplane()
    .center(slot_offset - jaw_length/2 + slot_length/2, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-wall_thickness*1.2)
)

rib = (
    slot
    .faces("<Y")
    .workplane()
    .center(-slot_offset + jaw_width/2 - rib_thickness/2, 0)
    .rect(rib_thickness, rib_height)
    .extrude(rib_protrusion)
)

result = (
    rib
    .edges(">Y")
    .fillet(outer_fillet)
)

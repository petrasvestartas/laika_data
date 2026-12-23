import cadquery as cq

plate_length = 80
plate_width = 60
plate_thickness = 5
corner_radius = 2
slot_length = 30
slot_width = 5
hole_diameter = 6
hole_counterbore_dia = 10
hole_counterbore_depth = 2
pad_diameter = 30
pad_height = 4
chamfer_size = 0.8
rib_width = 4
rib_height = 3
rib_spacing = 20
rib_offset = 10

base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width, centered=True)
    .extrude(plate_thickness)
    .edges(">Z")
    .fillet(corner_radius)
)

base = (
    base
    .faces(">Z")
    .workplane()
    .center(0, plate_width/2 - slot_width/2)
    .slot2D(slot_length, slot_width)
    .cutBlind(-plate_thickness)
    .center(0, -plate_width + slot_width)
    .slot2D(slot_length, slot_width)
    .cutBlind(-plate_thickness)
)

hole_positions = [
    (plate_length/2 - 10, plate_width/2 - 10),
    (-plate_length/2 + 10, plate_width/2 - 10),
    (-plate_length/2 + 10, -plate_width/2 + 10),
    (plate_length/2 - 10, -plate_width/2 + 10),
]
for x, y in hole_positions:
    base = (
        base
        .faces(">Z")
        .workplane()
        .center(x, y)
        .cskHole(hole_counterbore_dia, hole_diameter, hole_counterbore_depth)
    )

rib_solid = cq.Workplane("XY")
rib_count = int((plate_length - 2 * rib_offset) // rib_spacing) + 1
for i in range(rib_count):
    x = -plate_length/2 + rib_offset + i * rib_spacing
    rib = (
        cq.Workplane("XY")
        .center(x, 0)
        .rect(rib_width, plate_width - 2*corner_radius, centered=True)
        .extrude(rib_height)
    )
    rib_solid = rib_solid.union(rib)

base = base.union(rib_solid)

pad = (
    cq.Workplane("XY")
    .circle(pad_diameter/2)
    .extrude(pad_height)
)

pad = pad.edges(">Z").chamfer(chamfer_size)

result = base.union(pad)

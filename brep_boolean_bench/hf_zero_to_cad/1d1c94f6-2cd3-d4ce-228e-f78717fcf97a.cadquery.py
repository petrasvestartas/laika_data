import cadquery as cq
import math

plate_length = 80.0
plate_width = 60.0
plate_thickness = 8.0
pocket_length = 40.0
pocket_width = 30.0
pocket_depth = 4.0
hole_diameter = 5.0
hole_radius = hole_diameter / 2.0
hole_pattern_radius = 25.0
hole_count = 8
hole_depth = 6.0
chamfer_distance = 1.0
fillet_radius = 1.5
slot_length = 20.0
slot_width = 6.0
rib_width = 6.0
rib_height = 4.0
rib_spacing = 20.0

result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

result = (
    result.faces(">Z").workplane()
    .rect(pocket_length, pocket_width)
    .cutBlind(pocket_depth)
)

result = (
    result.faces(">Z").workplane()
    .polarArray(hole_pattern_radius, 0, 360, hole_count)
    .circle(hole_radius)
    .cutBlind(hole_depth)
)

result = (
    result.faces("<X").workplane()
    .center(-plate_length / 2, 0)
    .rect(slot_length, slot_width)
    .cutBlind(plate_thickness)
)

result = (
    result.faces(">X").workplane()
    .center(plate_length / 2, 0)
    .rect(slot_length, slot_width)
    .cutBlind(plate_thickness)
)

rib_positions = [ -rib_spacing, 0, rib_spacing ]
for y in rib_positions:
    result = (
        result.faces(">Z").workplane()
        .pushPoints([(0, y)])
        .rect(rib_width, plate_length)
        .extrude(rib_height)
    )

result = result.edges("|Z").chamfer(chamfer_distance)
result = result.faces(">Z").edges().fillet(fillet_radius)

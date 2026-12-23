import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
rib_height = 4.0
rib_width = 15.0
keyhole_circle_dia = 12.0
keyhole_slot_width = 10.0
keyhole_slot_length = 30.0
hole_diameter = 5.0
countersink_diameter = 8.0
countersink_angle = 82.0
countersink_depth = 3.0
fillet_radius = 1.5
countersink_offset_x = 30.0

base_plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

rib = (
    base_plate.faces("<Z")
    .workplane()
    .rect(plate_length, rib_width)
    .extrude(-rib_height)
)

result = base_plate.union(rib)

result = (
    result.faces(">Z")
    .workplane()
    .rect(keyhole_slot_length, keyhole_slot_width)
    .center(-keyhole_circle_dia/2, 0)
    .cutBlind(-plate_thickness)
)

result = (
    result.faces(">Z")
    .workplane()
    .circle(keyhole_circle_dia/2)
    .center(keyhole_slot_length/2, 0)
    .cutBlind(-plate_thickness)
)

result = result.faces(">Z").edges().fillet(fillet_radius)

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints([(-countersink_offset_x, 0), (countersink_offset_x, 0)])
    .cskHole(hole_diameter, countersink_diameter, countersink_angle, countersink_depth)
)

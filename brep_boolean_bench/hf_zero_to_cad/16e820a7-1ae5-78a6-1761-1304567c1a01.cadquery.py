import cadquery as cq
import math

plate_length = 80.0
plate_width = 80.0
plate_thickness = 5.0
rib_width = 5.0
rib_height = 2.0
slot_length = 8.0
slot_width = 4.0
slot_spacing_x = 12.0
slot_spacing_y = 8.0
num_rows = 6
num_cols = 8
offset_x = slot_spacing_x / 2.0
chamfer_distance = 0.5

base_plate = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

rib = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(rib_height)
    .faces('>Z')
    .workplane()
    .rect(plate_length - 2 * rib_width, plate_width - 2 * rib_width)
    .cutBlind(-rib_height)
)

plate_with_rib = base_plate.union(rib)

points = []
for row in range(num_rows):
    y = -plate_width/2 + rib_width + slot_width/2 + row * slot_spacing_y
    x_start = -plate_length/2 + rib_width + slot_width/2 + (offset_x if row % 2 else 0)
    for col in range(num_cols):
        x = x_start + col * slot_spacing_x
        if (
            x - slot_length/2 > -plate_length/2 + rib_width and
            x + slot_length/2 < plate_length/2 - rib_width and
            y - slot_width/2 > -plate_width/2 + rib_width and
            y + slot_width/2 < plate_width/2 - rib_width
        ):
            points.append((x, y))

result = (
    plate_with_rib
    .faces('>Z')
    .workplane()
    .pushPoints(points)
    .rect(slot_length, slot_width)
    .cutBlind(- (plate_thickness + rib_height))
    .edges('>Z')
    .chamfer(chamfer_distance)
)

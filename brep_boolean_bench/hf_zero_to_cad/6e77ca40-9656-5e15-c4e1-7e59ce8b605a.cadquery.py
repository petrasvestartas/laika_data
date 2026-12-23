import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
tab_width = 15.0
tab_height = 5.0
vent_diameter = 4.0
vent_spacing_x = 10.0
vent_spacing_y = 10.0
vent_rows = 5
vent_cols = 6
chamfer_distance = 1.0
mount_hole_dia = 5.0
mount_hole_offset_x = 20.0
mount_hole_offset_y = 15.0
rib_width = 4.0
rib_spacing = 20.0
rib_height = 2.0

base_sketch = (
    cq.Sketch()
    .segment((-plate_length/2, -plate_width/2), (plate_length/2, -plate_width/2))
    .segment((plate_length/2, -plate_width/2), (plate_length/2, -plate_width/2 + tab_height))
    .segment((plate_length/2, -plate_width/2 + tab_height), (plate_length/2 - tab_width, -plate_width/2 + tab_height))
    .segment((plate_length/2 - tab_width, -plate_width/2 + tab_height), (plate_length/2 - tab_width, plate_width/2))
    .segment((plate_length/2 - tab_width, plate_width/2), (-plate_length/2, plate_width/2))
    .close()
    .assemble()
)

result = (
    cq.Workplane("XY")
    .placeSketch(base_sketch)
    .extrude(plate_thickness)
)

mount_hole_positions = [
    (-mount_hole_offset_x, -mount_hole_offset_y),
    (mount_hole_offset_x, -mount_hole_offset_y),
    (-mount_hole_offset_x, mount_hole_offset_y),
    (mount_hole_offset_x, mount_hole_offset_y),
]

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(mount_hole_positions)
    .hole(mount_hole_dia)
)

x_start = - (vent_cols - 1) / 2 * vent_spacing_x
y_start = - (vent_rows - 1) / 2 * vent_spacing_y
vent_points = [
    (x_start + i * vent_spacing_x, y_start + j * vent_spacing_y)
    for i in range(vent_cols)
    for j in range(vent_rows)
]

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(vent_points)
    .hole(vent_diameter)
)

rib_positions = [
    (-plate_length/2 + rib_spacing, -plate_width/2 + rib_spacing),
    (plate_length/2 - rib_spacing, -plate_width/2 + rib_spacing),
    (-plate_length/2 + rib_spacing, plate_width/2 - rib_spacing),
    (plate_length/2 - rib_spacing, plate_width/2 - rib_spacing),
]

result = (
    result.faces("<Z")
    .workplane()
    .pushPoints(rib_positions)
    .rect(rib_width, rib_width)
    .extrude(rib_height)
)

result = result.edges("|Z").chamfer(chamfer_distance)

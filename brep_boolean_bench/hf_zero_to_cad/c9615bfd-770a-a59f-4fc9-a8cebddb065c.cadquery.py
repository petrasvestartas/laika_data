import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
central_cut_diameter = 15.0
keyslot_length = 30.0
keyslot_width = 10.0
keyslot_offset_y = 12.0
hole_diameter = 5.0
hole_margin = 10.0
hole_spacing_x = 20.0
hole_spacing_y = 25.0
num_holes_x = 3
num_holes_y = 2
chamfer_distance = 0.5
rib_width = 10.0
rib_height = 2.0
rib_length = plate_length - 2 * hole_margin
keyslot_end_radius = keyslot_width / 2.0

base_sketch = (
    cq.Sketch()
    .rect(plate_length, plate_width)
    .circle(central_cut_diameter / 2.0, mode="s")
)

base = (
    cq.Workplane("XY")
    .center(-plate_length / 2.0, -plate_width / 2.0)
    .placeSketch(base_sketch)
    .extrude(plate_thickness)
)

rib_sketch = (
    cq.Sketch()
    .rect(rib_length, rib_width)
)

rib = (
    cq.Workplane("XY")
    .center(-rib_length / 2.0, -rib_width / 2.0)
    .placeSketch(rib_sketch)
    .extrude(rib_height)
    .translate((0, 0, plate_thickness))
)

pre_chamfer = base.union(rib)
pre_chamfer = pre_chamfer.edges("|Z").chamfer(chamfer_distance)

keyslot_center_y = -plate_width / 2.0 + keyslot_offset_y
assembly = (
    pre_chamfer
    .faces(">Z")
    .workplane()
    .center(0, keyslot_center_y)
    .rect(keyslot_length, keyslot_width)
    .cutBlind(-plate_thickness)
    .center(keyslot_length / 2.0, 0)
    .circle(keyslot_end_radius)
    .cutBlind(-plate_thickness)
)

hole_positions = []
start_x = -plate_length / 2.0 + hole_margin
start_y = -plate_width / 2.0 + hole_margin
for i in range(num_holes_x):
    for j in range(num_holes_y):
        x = start_x + i * hole_spacing_x
        y = start_y + j * hole_spacing_y
        hole_positions.append((x, y))

assembly = (
    assembly
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

result = assembly

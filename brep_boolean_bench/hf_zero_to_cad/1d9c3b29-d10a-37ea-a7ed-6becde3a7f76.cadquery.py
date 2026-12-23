import cadquery as cq

# Dimensions
overall_width = 80.0
overall_height = 50.0
thickness = 4.0
central_cut_width = 20.0
central_cut_height = 12.0
mounting_notch_width = 6.0
mounting_notch_depth = 10.0
rib_width = 8.0
rib_height = 6.0
rib_rows = 2
rib_cols = 2
rib_spacing_x = 25.0
rib_spacing_y = 20.0
slot_length = 30.0
slot_width = 4.0
slot_rows = 2
slot_cols = 1
slot_spacing_x = 30.0
slot_spacing_y = 25.0
tap_diameter = 5.0
chamfer_size = 0.5

# Base sketch with outer profile, central cutout, side notch
base_sketch = (
    cq.Sketch()
    .rect(overall_width, overall_height, mode='a')
    .rect(central_cut_width, central_cut_height, mode='s')
    .slot(mounting_notch_depth, mounting_notch_width, mode='s', angle=0)
)

# Extrude base plate
base_plate = cq.Workplane('XY').placeSketch(base_sketch).extrude(thickness)

# Add reinforcement ribs on top
ribs = (
    base_plate.faces('>Z')
    .workplane()
    .rarray(rib_spacing_x, rib_spacing_y, rib_cols, rib_rows)
    .rect(rib_width, rib_width)
    .extrude(rib_height)
)

# Cut slots through plate and ribs
slot_depth = thickness + rib_height
slots = (
    ribs.faces('>Z')
    .workplane()
    .rarray(slot_spacing_x, slot_spacing_y, slot_cols, slot_rows)
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Drill tapped hole at center of central cutout
hole_center = (
    slots.faces('>Z')
    .workplane()
    .center(0, 0)
    .hole(tap_diameter)
)

# Chamfer external edges on bottom face to avoid internal complexities
result = (
    hole_center.faces('<Z')
    .edges()
    .chamfer(chamfer_size)
)

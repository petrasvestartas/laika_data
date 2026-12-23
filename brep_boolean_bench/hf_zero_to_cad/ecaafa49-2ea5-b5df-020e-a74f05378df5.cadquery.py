import cadquery as cq

# Dimensions
plate_length = 80.0
plate_width = 50.0
plate_thickness = 8.0
draft_angle = 5.0  # degrees
inner_length = 60.0
inner_width = 30.0
slot_length = 40.0
slot_width = 5.0
pin_hole_diameter = 4.0
pin_rows = 2
pin_cols = 3
pin_spacing_x = 20.0
pin_spacing_y = 15.0
mount_hole_diameter = 5.0
mount_hole_offset = 5.0
fillet_radius = 2.0
chamfer_distance = 0.5

# Base plate with draft
base_plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness, taper=draft_angle)
)

# Pocket cutout for weight reduction
pocket = (
    base_plate
    .faces("<Z")
    .workplane()
    .rect(inner_length, inner_width)
    .cutThruAll()
)

# Central rounded slot for ejector travel
slot = (
    pocket
    .faces("<Z")
    .workplane()
    .center(0, 0)
    .slot2D(slot_length, slot_width)
    .cutThruAll()
)

# Pattern of ejector pin holes within the slot area
hole_grid_points = []
start_x = -((pin_cols - 1) * pin_spacing_x) / 2.0
start_y = -((pin_rows - 1) * pin_spacing_y) / 2.0
for i in range(pin_cols):
    for j in range(pin_rows):
        hole_grid_points.append((start_x + i * pin_spacing_x, start_y + j * pin_spacing_y))

pin_holes = (
    slot
    .faces("<Z")
    .workplane()
    .pushPoints(hole_grid_points)
    .hole(pin_hole_diameter)
)

# Mounting holes at four corners
mx = plate_length/2 - mount_hole_offset - mount_hole_diameter/2
my = plate_width/2 - mount_hole_offset - mount_hole_diameter/2
mount_points = [
    ( mx,  my),
    (-mx,  my),
    (-mx, -my),
    ( mx, -my)
]
result = (
    pin_holes
    .faces("<Z")
    .workplane()
    .pushPoints(mount_points)
    .hole(mount_hole_diameter)
    .edges("|Z")
    .fillet(fillet_radius)
    .edges("<Z")
    .chamfer(chamfer_distance)
)

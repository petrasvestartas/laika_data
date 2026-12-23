import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 50.0
plate_thickness = 12.0
rib_height = 5.0
rib_width = 5.0
mount_hole_diameter = 8.0
counter_diameter = 12.0
countersink_depth = 3.0
thread_clearance_diameter = 6.5
thread_length = 10.0
chamfer_size = 0.5
mount_hole2_diameter = 4.0
mount_hole2_offset_x = plate_length/2 - 10.0
mount_hole2_offset_y = plate_width/2 - 10.0

# Base plate solid
base_plate = (
    cq.Workplane("XY")
    .sketch()
    .rect(plate_length, plate_width)
    .finalize()
    .extrude(plate_thickness)
)

# Central threaded insert feature
base_plate = (
    base_plate
    .faces(">Z")
    .workplane()
    .hole(mount_hole_diameter)
)
base_plate = (
    base_plate
    .faces(">Z")
    .workplane()
    .circle(counter_diameter / 2)
    .cutBlind(countersink_depth)
)
base_plate = (
    base_plate
    .faces(">Z")
    .workplane()
    .circle(thread_clearance_diameter / 2)
    .cutBlind(thread_length)
)

# Peripheral rib (raised edge around the plate)
rib_sketch = (
    cq.Workplane("XY")
    .sketch()
    .rect(plate_length + 2 * rib_width, plate_width + 2 * rib_width)
    .rect(plate_length, plate_width)
    .finalize()
)
rib = rib_sketch.extrude(rib_height)

# Combine base and rib
result = base_plate.union(rib)

# Additional mounting holes (four M4 holes near corners)
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints([
        ( mount_hole2_offset_x,  mount_hole2_offset_y),
        (-mount_hole2_offset_x,  mount_hole2_offset_y),
        ( mount_hole2_offset_x, -mount_hole2_offset_y),
        (-mount_hole2_offset_x, -mount_hole2_offset_y),
    ])
    .hole(mount_hole2_diameter)
)

# Chamfers on vertical outer edges of the combined part
result = result.edges("|Z").chamfer(chamfer_size)

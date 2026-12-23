import cadquery as cq

# Parameters
arm_length = 80.0
arm_width = 30.0
arm_thickness = 15.0
keyway_length = 60.0
keyway_width = 8.0
keyway_depth = 6.0
mount_hole_diameter = 5.0
hole_spacing_x = 30.0
hole_spacing_y = 12.0
rows = 2
cols = 3
mount_margin_x = 10.0
mount_margin_y = 10.0
rib_width = 12.0
rib_height = 4.0
rib_offset_y = 0.0
pocket_length = 40.0
pocket_width = 20.0
pocket_depth = 5.0
chamfer_size = 1.0

# Base arm extrusion
result = (
    cq.Workplane("XY")
    .rect(arm_length, arm_width)
    .extrude(arm_thickness)
)

# Integrated keyway slot on +Y side
result = (
    result
    .faces(">Y")
    .workplane()
    .center(-arm_length/2 + (arm_length - keyway_length)/2 + 0, 0)  # align keyway centrally along X
    .rect(keyway_length, keyway_width)
    .cutBlind(keyway_depth)
)

# Top surface rib for reinforcement
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, rib_offset_y)
    .rect(rib_width, arm_length)
    .extrude(rib_height)
)

# Bottom weight reduction pocket
result = (
    result
    .faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(pocket_length, pocket_width)
    .cutBlind(pocket_depth)
)

# Mounting hole pattern (6 holes in two rows)
# Generate grid points
points = []
start_x = -arm_length/2 + mount_margin_x
start_y = -arm_width/2 + mount_margin_y
for i in range(cols):
    for j in range(rows):
        x = start_x + i * hole_spacing_x
        y = start_y + j * hole_spacing_y
        points.append((x, y))

result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(mount_hole_diameter)
)

# Apply uniform chamfer to all outer edges
result = result.edges("|Z").chamfer(chamfer_size)

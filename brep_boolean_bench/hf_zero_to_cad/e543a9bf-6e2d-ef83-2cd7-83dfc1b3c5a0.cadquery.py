import cadquery as cq

# Parameters
overall_height = 80.0
slot_width_initial = 20.0
slot_length = 60.0
platform_radius = 40.0
rib_width = 5.0
rib_height = 12.0
chamfer_distance = 1.0
hole_diameter = 6.0
hole_depth = 5.0
hole_grid_rows = 2
hole_grid_cols = 3
hole_grid_spacing = 30.0
step_count = 5

step_height = overall_height / step_count

# Base loft profiles
model = cq.Workplane('XY').rect(slot_width_initial, slot_length)
for i in range(1, step_count):
    interp = i / step_count
    width = slot_width_initial + (2 * platform_radius - slot_width_initial) * interp
    offset = i * step_height
    model = model.workplane(offset=offset).rect(width, slot_length)
model = model.workplane(offset=overall_height).circle(platform_radius)
result = model.loft(combine=True)

# Side rib on +X face
rib = result.faces('>X').workplane().rect(rib_width, rib_height).extrude(overall_height, combine=True)
result = result.union(rib)

# Hole grid on top platform
x_start = -(hole_grid_cols - 1) * hole_grid_spacing / 2
y_start = -(hole_grid_rows - 1) * hole_grid_spacing / 2
points = []
for col in range(hole_grid_cols):
    for row in range(hole_grid_rows):
        points.append((x_start + col * hole_grid_spacing, y_start + row * hole_grid_spacing))
result = result.faces('>Z').workplane().pushPoints(points).hole(diameter=hole_diameter, depth=hole_depth)

# Chamfer edges on the rib side face for safety
result = result.faces('>X').edges().chamfer(chamfer_distance)

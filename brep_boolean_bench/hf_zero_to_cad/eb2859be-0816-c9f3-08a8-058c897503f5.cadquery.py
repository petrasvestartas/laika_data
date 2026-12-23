import cadquery as cq

# Parameters
base_length = 100
base_width = 30
base_thickness = 15
pocket_margin = 10
pocket_length = base_length - 2 * pocket_margin
channel_width = 12
channel_depth = 8
hole_diameter = 5
hole_depth = 6
hole_rows = 2
hole_cols = 3
hole_spacing_x = pocket_length / (hole_cols + 1)
hole_spacing_y = (base_width - channel_width) / (hole_rows + 1)
fillet_radius = 2
chamfer_distance = 1

# Base block with outer fillet
result = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_thickness)
    .edges()
    .fillet(fillet_radius)
)

# Channel pocket (blind) on top face
result = (
    result
    .faces('>Z')
    .workplane()
    .rect(pocket_length, channel_width)
    .cutBlind(channel_depth)
)

# Patterned blind holes on top surface, placed symmetrically left and right of channel
start_x = -pocket_length/2 + hole_spacing_x
start_y_top = channel_width/2 + hole_spacing_y/2
start_y_bottom = -channel_width/2 - hole_spacing_y/2
points = []
for i in range(hole_cols):
    x = start_x + i * hole_spacing_x
    points.append((x, start_y_top))
    points.append((x, start_y_bottom))

result = (
    result
    .faces('>Z')
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter, hole_depth)
)

# Chamfer top face perimeter edges
result = (
    result
    .faces('>Z')
    .edges()
    .chamfer(chamfer_distance)
)

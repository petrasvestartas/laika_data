import cadquery as cq

# Parameters
leaf_width = 80.0
leaf_height = 50.0
leaf_thickness = 3.0
corner_radius = 5.0
bevel_chamfer = 0.5
hole_diameter = 4.0
hole_depth = leaf_thickness - 0.5
hole_spacing_x = 12.0
hole_spacing_y = 12.0
hole_rows = 3
hole_cols = 5
hinge_slot_width = 6.0
hinge_slot_length = leaf_height - 20.0
rib_width = 6.0
rib_height = 10.0
rib_spacing = 15.0
central_pocket_width = 30.0
central_pocket_height = 20.0
central_pocket_depth = leaf_thickness - 0.8

# Base leaf rectangular plate
result = (
    cq.Workplane("XY")
    .rect(leaf_width, leaf_height)
    .extrude(leaf_thickness)
)
result = result.edges("|Z").fillet(corner_radius)

# Hinge slot
result = (
    result.faces(">Z")
    .workplane()
    .center(-leaf_width/2 + hinge_slot_length/2, 0)
    .rect(hinge_slot_length, hinge_slot_width)
    .cutBlind(leaf_thickness)
)

# Central blind pocket
result = (
    result.faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(central_pocket_width, central_pocket_height)
    .cutBlind(central_pocket_depth)
)

# Blind ribs grid
rib_start_x = -leaf_width/2 + rib_spacing
rib_start_y = -leaf_height/2 + rib_spacing
rib_points = []
max_i = int((leaf_width - 2 * rib_spacing) // rib_spacing)
max_j = int((leaf_height - 2 * rib_spacing) // rib_spacing)
for i in range(max_i + 1):
    for j in range(max_j + 1):
        x = rib_start_x + i * rib_spacing
        y = rib_start_y + j * rib_spacing
        if x < -leaf_width/2 + hinge_slot_length + 2:
            continue
        if abs(x) < central_pocket_width/2 + 2 and abs(y) < central_pocket_height/2 + 2:
            continue
        rib_points.append((x, y))

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(rib_points)
    .rect(rib_width, rib_height)
    .cutBlind(leaf_thickness * 0.6)
)

# Blind holes array
hole_start_x = -leaf_width/2 + corner_radius + hole_spacing_x/2 + 5
hole_start_y = -leaf_height/2 + corner_radius + hole_spacing_y/2 + 5
hole_points = []
for col in range(hole_cols):
    for row in range(hole_rows):
        x = hole_start_x + col * hole_spacing_x
        y = hole_start_y + row * hole_spacing_y
        if x > -leaf_width/2 + hinge_slot_length + 2:
            continue
        if abs(x) < central_pocket_width/2 + 2 and abs(y) < central_pocket_height/2 + 2:
            continue
        hole_points.append((x, y))

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(hole_points)
    .circle(hole_diameter/2)
    .cutBlind(hole_depth)
)

# Apply bevel chamfer to top perimeter edges
result = result.faces(">Z").edges().chamfer(bevel_chamfer)

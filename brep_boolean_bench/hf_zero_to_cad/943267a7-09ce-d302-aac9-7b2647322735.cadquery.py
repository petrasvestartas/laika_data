import cadquery as cq

# Dimensions (max 100 units) for a bracket
bracket_length = 90.0
bracket_width = 70.0
bracket_thickness = 5.0
rim_fillet_radius = 4.0
central_hole_diameter = 20.0
mount_hole_diameter = 6.0
mount_hole_offset_x = 30.0
mount_hole_offset_y = 20.0
mount_hole_clearance = 2.0
hex_side = 6.0
hex_chamfer = 0.5
# Derived geometry
hex_height = (3 ** 0.5) * hex_side
hex_horizontal_spacing = 1.5 * hex_side
hex_vertical_spacing = hex_height
inner_length = bracket_length - 2 * rim_fillet_radius
inner_width = bracket_width - 2 * rim_fillet_radius
# Base plate with rounded rim
result = (
    cq.Workplane("XY")
    .rect(bracket_length, bracket_width)
    .extrude(bracket_thickness)
    .edges("|Z")
    .fillet(rim_fillet_radius)
)
# Central through hole
result = (
    result.faces(">Z")
    .workplane()
    .hole(central_hole_diameter)
)
# Mounting holes (four, symmetric)
mount_positions = [
    ( mount_hole_offset_x,  mount_hole_offset_y),
    (-mount_hole_offset_x,  mount_hole_offset_y),
    ( mount_hole_offset_x, -mount_hole_offset_y),
    (-mount_hole_offset_x, -mount_hole_offset_y),
]
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(mount_positions)
    .hole(mount_hole_diameter + mount_hole_clearance)
)
# Generate honeycomb lattice points within inner area
points = []
rows = int(inner_width / hex_vertical_spacing) + 2
cols = int(inner_length / hex_horizontal_spacing) + 2
start_x = -inner_length / 2
start_y = -inner_width / 2
for row in range(rows):
    y = start_y + row * hex_vertical_spacing
    x_offset = (hex_horizontal_spacing / 2) if (row % 2) else 0
    for col in range(cols):
        x = start_x + x_offset + col * hex_horizontal_spacing
        if (abs(x) <= inner_length/2) and (abs(y) <= inner_width/2):
            points.append((x, y))
# Create honeycomb cutout as extruded hexagons
honeycomb = (
    cq.Workplane("XY")
    .pushPoints(points)
    .polygon(6, hex_side)
    .extrude(bracket_thickness)
    .edges()
    .chamfer(hex_chamfer)
)
# Cut honeycomb through the plate
result = result.cut(honeycomb)

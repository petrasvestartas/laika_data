import cadquery as cq

# Dimensions (max 100 units)
plate_length = 80.0
plate_width = 50.0
plate_thickness = 8.0

# Groove parameters
groove_margin = 5.0  # distance from plate edges to groove start
groove_width = 12.0
groove_depth = 3.0
groove_fillet = 1.0

# Edge treatment
outer_fillet_radius = 1.0
edge_chamfer = 0.5

# Coolant hole pattern
hole_diameter = 4.0
hole_rows = 4
hole_columns = 5
hole_margin_x = 8.0
hole_margin_y = 8.0

# Base plate with outer vertical fillet
base_plate = cq.Workplane("XY").box(plate_length, plate_width, plate_thickness, centered=True)
base_plate_fillet = base_plate.edges("|Z").fillet(outer_fillet_radius)

# Recessed groove on top surface
groove_profile_length = plate_length - 2 * groove_margin
# Sketch rectangle for groove
groove = (
    cq.Workplane("XY", origin=(0, 0, plate_thickness / 2))
    .center(-groove_profile_length / 2, -groove_width / 2)
    .rect(groove_profile_length, groove_width)
    .extrude(-groove_depth)
    .edges("<<Z")
    .fillet(groove_fillet)
)

# Subtract groove from plate
plate_with_groove = base_plate_fillet.cut(groove)
# Apply bottom chamfer
plate_prepped = (
    plate_with_groove
    .faces("<Z")
    .edges()
    .chamfer(edge_chamfer)
)

# Generate coolant hole positions
x_positions = [-(plate_width/2 - hole_margin_x) + i * (plate_width - 2*hole_margin_x)/(hole_columns-1) for i in range(hole_columns)]
y_positions = [-(plate_length/2 - hole_margin_y) + j * (plate_length - 2*hole_margin_y)/(hole_rows-1) for j in range(hole_rows)]
hole_points = [(x, y) for y in y_positions for x in x_positions]

# Add holes through the plate
result = (
    plate_prepped
    .faces("<Z")
    .workplane()
    .pushPoints(hole_points)
    .hole(hole_diameter)
)

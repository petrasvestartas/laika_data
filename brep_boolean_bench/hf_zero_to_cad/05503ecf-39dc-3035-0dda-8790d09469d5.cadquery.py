import cadquery as cq

# Base dimensions
base_width = 80.0
base_length = 60.0
base_thickness = 5.0

# Frame parameters
frame_margin = 5.0          # distance from outer edge of base to outer edge of frame
frame_thickness = 5.0       # wall thickness of the raised frame
frame_height = 8.0

# Fillet radii
fillet_radius_side = 2.0
fillet_radius_bottom = 1.0
fillet_radius_top = 1.5

# Socket head screw parameters (countersunk)
screw_diameter = 4.0
csk_diameter = 7.0
csk_depth = 4.0

# Hole grid layout (3 rows x 4 columns = 12 holes)
hole_rows = 3
hole_cols = 4

# Derived dimensions
inner_frame_width = base_width - 2 * frame_margin - 2 * frame_thickness
inner_frame_length = base_length - 2 * frame_margin - 2 * frame_thickness

# Base plate creation
result = (
    cq.Workplane("XY")
    .box(base_width, base_length, base_thickness, centered=(True, True, False))
    .edges("|Z").fillet(fillet_radius_side)
    .faces("<Z").fillet(fillet_radius_bottom)
    .faces(">Z")
    .workplane()
    .rect(base_width - 2 * frame_margin, base_length - 2 * frame_margin)
    .extrude(frame_height)
    .faces(">Z")
    .workplane()
    .rect(inner_frame_width, inner_frame_length)
    .cutBlind(-frame_height)
    .edges("|Z").fillet(fillet_radius_side)
    .faces(">Z").edges().fillet(fillet_radius_top)
    .faces(">Z")
    .workplane()
)

# Generate hole positions (grid centered within inner frame area)
points = []
if hole_cols > 1:
    x_spacing = inner_frame_width / (hole_cols - 1)
else:
    x_spacing = 0
if hole_rows > 1:
    y_spacing = inner_frame_length / (hole_rows - 1)
else:
    y_spacing = 0
for i in range(hole_cols):
    for j in range(hole_rows):
        x = -inner_frame_width / 2 + i * x_spacing
        y = -inner_frame_length / 2 + j * y_spacing
        points.append((x, y))

result = (
    result
    .pushPoints(points)
    .cskHole(screw_diameter, csk_diameter, csk_depth)
)

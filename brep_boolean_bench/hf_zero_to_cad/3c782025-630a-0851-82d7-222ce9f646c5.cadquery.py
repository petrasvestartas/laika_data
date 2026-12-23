import cadquery as cq

# Dimensions (scaled, max 100)
base_length = 80.0
base_width = 60.0
base_thickness = 6.0
frame_margin = 5.0
frame_height = 8.0
rib_thickness = 3.0
rib_height = 4.0
hole_diameter = 5.0
cbore_diameter = 8.0
cbore_depth = 2.0
hole_spacing_x = 20.0
hole_spacing_y = 25.0
chamfer_size = 0.5

# Base plate with bottom chamfer
base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges("|Z")
    .chamfer(chamfer_size)
)

# Peripheral rib surrounding the base
rib_outer = (
    cq.Workplane("XY")
    .box(base_length + 2 * rib_thickness, base_width + 2 * rib_thickness, rib_height, centered=(True, True, False))
)
rib_inner = (
    cq.Workplane("XY")
    .box(base_length, base_width, rib_height + 0.1, centered=(True, True, False))
)
rib = rib_outer.cut(rib_inner)

# Raised rectangular frame on top of the base
frame_outer = (
    cq.Workplane("XY")
    .box(base_length, base_width, frame_height, centered=(True, True, False))
    .translate((0, 0, base_thickness))
)
inner_length = base_length - 2 * frame_margin
inner_width = base_width - 2 * frame_margin
frame_inner_cut = (
    cq.Workplane("XY")
    .box(inner_length, inner_width, frame_height + 0.1, centered=(True, True, False))
    .translate((0, 0, base_thickness))
)
frame = frame_outer.cut(frame_inner_cut)

# Assemble all components
combined = base.union(rib).union(frame)

# Define a 5 x 2 grid of hole positions
cols = 5
rows = 2
off_x = (cols - 1) * hole_spacing_x / 2.0
off_y = (rows - 1) * hole_spacing_y / 2.0
hole_positions = [
    (i * hole_spacing_x - off_x, j * hole_spacing_y - off_y)
    for i in range(cols)
    for j in range(rows)
]

total_thickness = base_thickness + frame_height

# Add through holes with 2 mm counterbore on the top face of the frame
result = (
    combined
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .cboreHole(hole_diameter, total_thickness, cbore_diameter, cbore_depth)
)

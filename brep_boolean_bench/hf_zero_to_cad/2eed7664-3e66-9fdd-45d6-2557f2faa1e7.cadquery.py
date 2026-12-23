import cadquery as cq

# Parameters
total_length = 80.0
web_height = 40.0
flange_len = 20.0
flange_thick = 8.0
web_thick = 6.0
fillet_radius = 2.0
chamfer_dist = 1.0
hole_diam = 4.0
hole_cols = 4
edge_margin = 2.0

# Derived dimensions
total_width = web_thick + 2 * flange_len
total_height = web_height + 2 * flange_thick
inner_cut_width = web_thick
inner_cut_height = web_height
hole_spacing = (flange_len - 2 * edge_margin) / (hole_cols - 1)

# Create outer block
outer = (
    cq.Workplane("XY")
    .rect(total_width, total_height)
    .extrude(total_length)
)

# Create inner cut to form C‑section
inner = (
    cq.Workplane("XY")
    .center(0, flange_thick)
    .rect(inner_cut_width, inner_cut_height)
    .extrude(total_length)
)

# Subtract inner volume
result = outer.cut(inner)

# Fillet interior vertical web edges
result = result.edges("|Z").fillet(fillet_radius)

# Chamfer all non‑vertical edges for safety
result = result.edges("not |Z").chamfer(chamfer_dist)

# Generate hole positions on flanges (both sides of web)
points = []
for i in range(hole_cols):
    x = web_thick/2 + edge_margin + i * hole_spacing
    points.append((x, 0))
    points.append((-x, 0))

# Top flange holes
result = (
    result.faces(">Y")
    .workplane()
    .pushPoints(points)
    .hole(hole_diam)
)

# Bottom flange holes
result = (
    result.faces("<Y")
    .workplane()
    .pushPoints(points)
    .hole(hole_diam)
)

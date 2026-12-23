import cadquery as cq

block_length = 80.0
block_width = 50.0
block_height = 15.0
step_height = 10.0
step_depth = 20.0
rib_thickness = 2.0
rib_height = 2.0
rib_spacing = 5.0
hole_diameter = 12.0
hole_depth = 10.0
edge_chamfer = 0.5

# Base block
base = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Cut step reduction pocket
step_pocket = (
    cq.Workplane("XY")
    .rect(step_depth, block_width)
    .extrude(block_height - step_height)
    .translate((-block_length/2 + step_depth/2, 0, step_height))
)
base = base.cut(step_pocket)

# Determine rib arrangement
rib_count = int((block_width - 2 * rib_spacing) / (rib_thickness + rib_spacing))
if rib_count < 1:
    rib_count = 1
rib_span = rib_count * rib_thickness + (rib_count - 1) * rib_spacing
rib_start = -rib_span/2 + rib_thickness/2

# Add ribs on top face
ribs = (
    base.faces(">Z").workplane()
    .pushPoints([
        (0, rib_start + i * (rib_thickness + rib_spacing))
        for i in range(rib_count)
    ])
    .rect(rib_thickness, block_length - step_depth)
    .extrude(rib_height)
)
base = base.union(ribs)

# Recessed hole on top face
hole = (
    base.faces(">Z").workplane()
    .center(0, 0)
    .hole(hole_diameter, depth=hole_depth)
)
base = base.cut(hole)

# Apply global edge chamfer
result = base.edges().chamfer(edge_chamfer)

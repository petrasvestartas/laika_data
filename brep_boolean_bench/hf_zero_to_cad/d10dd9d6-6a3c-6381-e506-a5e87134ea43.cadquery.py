import cadquery as cq

# Key dimensions (max 100 units)
base_length = 80.0
base_width = 40.0
base_thickness = 8.0
step_height = 12.0
step_width = 30.0
rib_count = 5
rib_thickness = 2.0
rib_spacing = (step_width - rib_thickness) / (rib_count + 1)
rib_height = 4.0
set_screw_diameter = 4.0
set_screw_head_diameter = 8.0
set_screw_head_depth = 2.0
set_screw_depth = 6.0
chamfer_size = 0.5

# Base plate
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Step on one side of the base (centered along width)
step = (
    cq.Workplane("XY")
    .center(-base_length / 2 + step_width / 2, 0)
    .rect(step_width, base_width)
    .extrude(step_height)
)

bracket = base.union(step)

# Ribs on top of the step (spanning the width of the step)
for i in range(rib_count):
    y_offset = -base_width / 2 + rib_spacing * (i + 1)
    rib = (
        cq.Workplane("XY")
        .center(-base_length / 2 + step_width / 2, y_offset)
        .workplane(offset=step_height)
        .rect(rib_thickness, rib_height)
        .extrude(base_thickness)
    )
    bracket = bracket.union(rib)

# Set screw countersunk pocket centered on step width, cut into step surface
bracket = (
    bracket.workplane()
    .center(-base_length / 2 + step_width / 2, 0)
    .cskHole(set_screw_diameter, set_screw_head_diameter, set_screw_head_depth, set_screw_depth)
)

# Chamfer vertical outer edges for safety
bracket = (
    bracket.edges("|Z")
    .chamfer(chamfer_size)
)

result = bracket
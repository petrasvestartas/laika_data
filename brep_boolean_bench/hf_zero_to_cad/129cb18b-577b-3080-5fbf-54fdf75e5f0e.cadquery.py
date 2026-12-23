import cadquery as cq

outer_width = 80.0
outer_height = 40.0
block_thickness = 30.0
wall_thickness = 5.0
corner_fillet = 2.0
mount_hole_dia = 6.0
mount_hole_offset = 10.0
cooling_channel_dia = 4.0
channel_spacing = 12.0
rib_height = 5.0
rib_width = 5.0
rib_spacing = 15.0

inner_width = outer_width - 2 * wall_thickness
inner_height = outer_height - 2 * wall_thickness

# Base block
base = (
    cq.Workplane('XY')
    .rect(outer_width, outer_height)
    .extrude(block_thickness)
)

# Interior cavity leaving top wall
cavity = (
    cq.Workplane('XY')
    .rect(inner_width, inner_height)
    .extrude(block_thickness - wall_thickness)
)
result = base.cut(cavity)

# Outer vertical fillet
result = result.edges("|Z").fillet(corner_fillet)

# Mounting holes through entire thickness
mount_hole = cq.Workplane('XY').circle(mount_hole_dia / 2).extrude(block_thickness + 1)
mount_positions = [
    ( outer_width/2 - mount_hole_offset,  outer_height/2 - mount_hole_offset),
    (-outer_width/2 + mount_hole_offset,  outer_height/2 - mount_hole_offset),
    (-outer_width/2 + mount_hole_offset, -outer_height/2 + mount_hole_offset),
    ( outer_width/2 - mount_hole_offset, -outer_height/2 + mount_hole_offset),
]
for x, y in mount_positions:
    result = result.cut(mount_hole.translate((x, y, 0)))

# Cooling channels: two rows of cylindrical holes, not cutting top wall
num_cols = int((inner_width - 2 * channel_spacing) / channel_spacing) + 1
row_ys = [-inner_height/4, inner_height/4]
for row_y in row_ys:
    channel_grid = (
        cq.Workplane('XY')
        .center(-inner_width/2 + channel_spacing, row_y)
        .rarray(channel_spacing, 0, num_cols, 1)
        .circle(cooling_channel_dia/2)
        .extrude(block_thickness - wall_thickness + 1)
    )
    result = result.cut(channel_grid)

# Bridges to link rows at ends (also not cutting top wall)
bridge_length = channel_spacing * (num_cols - 1)
bridge = (
    cq.Workplane('XY')
    .rect(cooling_channel_dia, bridge_length)
    .extrude(block_thickness - wall_thickness + 1)
)
for x_offset in [-inner_width/2 + channel_spacing, inner_width/2 - channel_spacing]:
    for y_offset in [row_ys[0] + inner_height/8, row_ys[1] - inner_height/8]:
        result = result.cut(bridge.translate((x_offset, y_offset, 0)))

# Ribs on top surface for stiffness
rib = (
    cq.Workplane('XY')
    .rect(rib_width, outer_width)
    .extrude(rib_height)
)
num_ribs = int((outer_height - 2*wall_thickness) / rib_spacing) + 1
rib_positions = [
    -outer_height/2 + wall_thickness + rib_spacing*i for i in range(num_ribs)
]
for y in rib_positions:
    result = result.union(rib.translate((0, y, block_thickness - rib_height)))

# Small interior fillet on vertical edges for safety
result = result.edges("|Z").fillet(0.5)

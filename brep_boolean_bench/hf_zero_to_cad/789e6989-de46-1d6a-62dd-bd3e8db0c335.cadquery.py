import cadquery as cq

# Parameters
channel_outer_width = 80.0
channel_outer_height = 50.0
channel_depth = 30.0
wall_thickness = 2.0
fillet_radius = 3.0
hole_diameter = 3.2
hole_count = 3
hole_spacing = 20.0

# Create thin-walled rectangular tube
tube = (
    cq.Workplane("XZ")
    .rect(channel_outer_width, channel_outer_height)
    .extrude(channel_depth)
    .shell(-wall_thickness)
)

# Cut away side wall to form U‑shaped channel (open on +X side)
cut_slab = (
    cq.Workplane("YZ")
    .rect(channel_depth, channel_outer_height)
    .extrude(wall_thickness * 3)
    .translate((channel_outer_width / 2.0, 0, 0))
)

channel = tube.cut(cut_slab)

# Apply fillet to inner corners for safety
channel = channel.fillet(fillet_radius)

# Compute inner width for hole placement on bottom interior face
inner_width = channel_outer_width - 2 * wall_thickness
start_x = -inner_width / 2.0 + wall_thickness
hole_positions = [start_x + i * hole_spacing for i in range(hole_count)]

# Add three clearance holes on the bottom interior face
result = (
    channel.faces("<Z")
    .workplane()
    .pushPoints([(x, 0) for x in hole_positions])
    .hole(hole_diameter)
)

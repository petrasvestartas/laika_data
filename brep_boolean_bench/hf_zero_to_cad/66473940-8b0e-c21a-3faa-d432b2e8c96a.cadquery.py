import cadquery as cq

# Parameters
channel_length = 80.0
inner_radius = 20.0
wall_thickness = 2.0
outer_radius = inner_radius + wall_thickness
knurl_height = 1.0
knurl_width = 0.5
knurl_depth = 0.6
knurl_pitch = 5.0
hole_diameter = 3.0
hole_spacing = 20.0
flange_thickness = 2.0
flange_extra_radius = 5.0
chamfer_size = 0.3

# Base thin-walled cylindrical channel
base = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(channel_length)
    .shell(-wall_thickness)
)

# Knurl block definition (radial cut on outer surface)
knurl_block = (
    cq.Workplane("YZ")
    .rect(knurl_width, knurl_height)
    .extrude(knurl_depth)
    .translate((outer_radius, 0, 0))
)

# Apply knurl pattern along length
num_knurl = int(channel_length / knurl_pitch) + 1
for i in range(num_knurl):
    z_pos = i * knurl_pitch
    base = base.cut(knurl_block.translate((0, 0, z_pos)))

# Hole cylinder definition (radial hole through wall)
hole_cyl = (
    cq.Workplane("YZ")
    .circle(hole_diameter / 2)
    .extrude(wall_thickness + 0.5)
    .translate(((inner_radius + wall_thickness / 2), 0, 0))
)

# Apply through-hole pattern along length
num_holes = int(channel_length / hole_spacing) + 1
for i in range(num_holes):
    z_pos = i * hole_spacing
    base = base.cut(hole_cyl.translate((0, 0, z_pos)))

# Add a flange at the top end for mounting and chamfering
flange = (
    cq.Workplane("XY")
    .circle(outer_radius + flange_extra_radius)
    .extrude(flange_thickness)
    .translate((0, 0, channel_length))
)

combined = base.union(flange)

# Chamfer the outer rim of the flange for safety
result = combined.faces(">Z").edges().chamfer(chamfer_size)

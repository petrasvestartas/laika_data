import cadquery as cq

# Adjustable parameters
channel_length = 80.0
channel_height = 30.0
channel_width = 20.0
wall_thickness = 1.0
chamfer_distance = 0.5
hole_diameter = 3.2
hole_spacing = 30.0
hole_offset_z = 10.0
hole_offset_y = 5.0

# Create a composite outer profile with a small relief notch
outer_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(channel_length, 0)
    .lineTo(channel_length, channel_height)
    .lineTo(channel_length - 10, channel_height)
    .lineTo(channel_length - 10, channel_height - 10)
    .lineTo(10, channel_height - 10)
    .lineTo(10, channel_height)
    .lineTo(0, channel_height)
    .close()
)

# Extrude the profile to obtain a solid block
block = outer_profile.extrude(channel_width)

# Produce a thin‑walled rectangular channel by shelling the block
channel = block.shell(-wall_thickness)

# Apply a uniform chamfer to the external edges for safety
channel = channel.edges().chamfer(chamfer_distance)

# Drill two tapped‑size holes on the interior wall (negative Y face)
result = (
    channel
    .faces("<Y")
    .workplane()
    .center(hole_offset_y, hole_offset_z)
    .hole(hole_diameter)
    .center(0, hole_spacing)
    .hole(hole_diameter)
)

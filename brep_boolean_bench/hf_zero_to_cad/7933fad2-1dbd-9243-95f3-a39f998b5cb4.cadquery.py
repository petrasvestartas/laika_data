import cadquery as cq

# Dimensions
length = 80.0
width = 60.0
height = 60.0
sheet_thickness = 2.0
rolled_edge_radius = 0.5
chamfer_distance = 0.2
hole_diameter = 4.0
hole_spacing = 12.0

# Base block
base = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Remove inner pocket to form L channel
pocket = (
    cq.Workplane("XY")
    .box(length, width - sheet_thickness, height - sheet_thickness, centered=(True, True, False))
    .translate((0, sheet_thickness / 2, sheet_thickness))
)

l_channel = base.cut(pocket)

# Apply rolled edge fillet to exterior edges parallel to Z
l_channel = l_channel.edges("|Z").fillet(rolled_edge_radius)

# Apply chamfer to inner corner edges where the channel meets the outer walls
l_channel = l_channel.edges("<<Z and (|X or |Y)").chamfer(chamfer_distance)

# Add perforated holes on the interior vertical wall (+Y direction)
usable_length = length - 2 * sheet_thickness
hole_count = int(usable_length // hole_spacing) + 1

l_channel = (
    l_channel
    .faces(">Y")
    .workplane(centerOption="CenterOfMass")
    .rarray(hole_spacing, 0, hole_count, 1)
    .hole(hole_diameter)
)

result = l_channel
import cadquery as cq

# Parameters
block_length = 80.0
block_width = 40.0
block_height = 20.0
bearing_diameter = 24.0
slot_width = 15.0
slot_margin = 5.0
slot_depth = block_width * 0.6
fillet_radius = 2.0
mount_hole_diameter = 5.0
mount_hole_spacing = 30.0
rib_thickness = 3.0
rib_pocket_depth = 5.0  # Depth of rib pockets from top surface
rib_spacing = 20.0

# Base block
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Bearing bore through the block (centered)
result = result.faces(">Z").workplane().hole(bearing_diameter)

# Side slot on +Y face
slot_length = block_length - 2 * slot_margin
result = (
    result.faces(">Y").workplane()
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Fillet interior edges of the slot (edges parallel to Y on the cut surface)
result = result.edges("|Y and >Z").fillet(fillet_radius)

# Mounting holes on top surface, arranged symmetrically about center
mount_points = [
    (-mount_hole_spacing/2, -mount_hole_spacing/2),
    ( mount_hole_spacing/2, -mount_hole_spacing/2),
    ( mount_hole_spacing/2,  mount_hole_spacing/2),
    (-mount_hole_spacing/2,  mount_hole_spacing/2)
]
result = (
    result.faces(">Z").workplane()
    .pushPoints(mount_points)
    .hole(mount_hole_diameter)
)

# Rib pockets for stiffness (running along length, spaced across width) on top surface
rib_count = int((block_width - 2 * rib_thickness) // rib_spacing) + 1
for i in range(rib_count):
    y_offset = -block_width/2 + rib_thickness + i * rib_spacing
    result = (
        result.faces(">Z").workplane()
        .center(0, y_offset)
        .rect(block_length - 2*rib_thickness, rib_thickness)
        .cutBlind(-rib_pocket_depth)
    )

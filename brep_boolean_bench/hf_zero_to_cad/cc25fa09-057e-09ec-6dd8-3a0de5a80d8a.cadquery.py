import cadquery as cq

# Adjustable parameters
channel_length = 80.0
outer_width = 60.0
outer_height = 40.0
wall_thickness = 1.5
corner_fillet = 0.5
blind_hole_diameter = 4.0
blind_hole_depth = 12.0
hole_spacing = 20.0
hole_offset = 15.0

# Composite outer profile with a central step
base_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(outer_width, 0)
    .lineTo(outer_width, outer_height)
    .lineTo(outer_width/2 + 5, outer_height)
    .lineTo(outer_width/2 + 5, outer_height - 10)
    .lineTo(outer_width/2 - 5, outer_height - 10)
    .lineTo(outer_width/2 - 5, outer_height)
    .lineTo(0, outer_height)
    .close()
)

# Extrude to create solid channel body
solid = base_profile.extrude(channel_length)

# Generate thin‑walled hollow channel
hollow = solid.shell(-wall_thickness)

# Apply fillet to outer vertical edges (before drilling)
filleted = hollow.edges("|Z").fillet(corner_fillet)

# Drill three blind holes on the interior left‑hand side wall (<X face)
hole_face = filleted.faces("<X")
holes = (
    hole_face.workplane()
    .pushPoints([
        (hole_offset, outer_height/2 - hole_spacing),
        (hole_offset, outer_height/2),
        (hole_offset, outer_height/2 + hole_spacing),
    ])
    .circle(blind_hole_diameter/2)
    .extrude(blind_hole_depth, combine=False)
)

# Subtract blind holes
result = filleted.cut(holes)

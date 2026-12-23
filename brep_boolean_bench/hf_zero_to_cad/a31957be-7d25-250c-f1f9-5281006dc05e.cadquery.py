import cadquery as cq

# Parameters
plate_length = 80
plate_width = 60
plate_thickness = 8
bottom_profile_length = plate_length - 10
bottom_profile_width = plate_width - 10
loft_top_length = 50
loft_top_width = 40
loft_height = 20
pocket_length = 30
pocket_width = 20
pocket_depth = 5
fastener_diameter = 5
fastener_counterbore_dia = 8
fastener_counterbore_depth = 2
fastener_rows = 2
fastener_cols = 3
fastener_spacing_x = 20
fastener_spacing_y = 25
fastener_offset_x = -15
fastener_offset_y = -10
chamfer_size = 2

# Base plate
base = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_thickness)

# Lofted support
support = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness)
    .rect(bottom_profile_length, bottom_profile_width)
    .workplane(offset=loft_height)
    .rect(loft_top_length, loft_top_width)
    .loft()
)

# Combine base and support
result = base.union(support)

# Recessed pocket on top surface
result = (
    result.faces(">Z")
    .workplane()
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
)

# Fastener pattern with counterbore on bottom surface
result = (
    result.faces("<Z")
    .workplane()
    .center(fastener_offset_x, fastener_offset_y)
    .rarray(fastener_spacing_x, fastener_spacing_y, fastener_cols, fastener_rows)
    .cboreHole(fastener_diameter, fastener_counterbore_dia, fastener_counterbore_depth)
)

# Chamfer outer vertical edges
result = result.edges("|Z").chamfer(chamfer_size)

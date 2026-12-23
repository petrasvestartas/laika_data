import cadquery as cq

# Parameters
collar_outer_diameter = 60.0
collar_thickness = 12.0
bore_diameter = 20.0
knurl_height = 1.2
knurl_width = 3.0
knurl_pitch = 6.0
knurl_rows = 2
chamfer_distance = 0.8

# Derived parameters
knurl_count = int((3.1416 * collar_outer_diameter) / knurl_pitch)
if knurl_count < 6:
    knurl_count = 6
row_spacing = knurl_height * 1.5

# Base collar body
body = (
    cq.Workplane("XY")
    .circle(collar_outer_diameter / 2)
    .extrude(collar_thickness)
)

# Central clearance bore (through hole)
body = body.faces("<Z").workplane().hole(bore_diameter)

# Chamfer outer edges for safety
body = body.edges().chamfer(chamfer_distance)

# Knurl generation on outer rim (multiple rows)
knurl_features = cq.Workplane("XY")
for row in range(knurl_rows):
    z_offset = collar_thickness - (row + 0.5) * row_spacing
    knurl_features = knurl_features.union(
        cq.Workplane("XY")
        .workplane(offset=z_offset)
        .polarArray((collar_outer_diameter / 2) - knurl_width / 2, 0, 360, knurl_count)
        .rect(knurl_width, knurl_width)
        .extrude(knurl_height)
    )

# Combine body with knurl features
result = body.union(knurl_features)

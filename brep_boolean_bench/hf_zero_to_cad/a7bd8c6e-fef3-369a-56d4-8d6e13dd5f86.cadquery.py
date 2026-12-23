import cadquery as cq

# Parameters
body_width = 60.0
body_height = 30.0
body_thickness = 3.0

tongue_length = 20.0
tongue_height = 8.0
tongue_thickness = 2.0

flex_gap_width = 0.8

rib_width = 10.0
rib_height = 5.0
rib_offset = 4.0

chamfer_distance = 0.5

# Base body solid
body = (
    cq.Workplane("XY")
    .rect(body_width, body_height)
    .extrude(body_thickness)
)

# Tongue solid (attached to the top edge of the body)
# Centered on X, positioned flush with the top of the body
tongue = (
    cq.Workplane("XY")
    .center(0, body_height / 2 + tongue_height / 2)
    .rect(tongue_length, tongue_height)
    .extrude(tongue_thickness)
)

# Rib solid (mounted on the top surface of the body, slightly back from the top edge)
rib = (
    cq.Workplane("XY")
    .center(0, body_height / 2 - rib_offset)
    .rect(rib_width, rib_height)
    .extrude(body_thickness)
)

# Combine body, tongue, and rib
combined = body.union(tongue).union(rib)

# Flex gap: narrow rectangular cut that severs the tongue from the body at the junction
flex_gap = (
    cq.Workplane("XY")
    .center(0, body_height / 2)
    .rect(flex_gap_width, tongue_thickness + 0.2)
    .extrude(body_thickness + tongue_thickness + 1)
)

combined = combined.cut(flex_gap)

# Chamfer the leading edge of the tongue (face normal +X)
combined = combined.faces(">X").edges().chamfer(chamfer_distance)

# Chamfer the outer top edges of the part for deburring (edges on the top face >Z)
combined = combined.faces(">Z").edges().chamfer(chamfer_distance)

result = combined
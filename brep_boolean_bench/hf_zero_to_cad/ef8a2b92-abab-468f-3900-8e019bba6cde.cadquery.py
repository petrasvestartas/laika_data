import cadquery as cq

# Dimensions (max 100 units scale)
base_radius = 30.0
knob_height = 55.0
rib_height = 8.0
rib_thickness = 4.0
shaft_radius = 8.0
shaft_length = 12.0
groove_width = 3.0
groove_depth = 4.0
groove_z_offset = 25.0
chamfer_distance = 1.5

# Main knob body with external rib created by revolving a composite profile
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_radius, 0)
    .lineTo(base_radius, knob_height - rib_height)
    .lineTo(base_radius + rib_thickness, knob_height - rib_height)
    .lineTo(base_radius + rib_thickness, knob_height)
    .lineTo(0, knob_height)
    .close()
)

result = (
    profile
    .revolve()
    .tag("knob_body")
)

# Add central shaft on top of knob
result = (
    result
    .faces(">Z")
    .workplane()
    .tag("shaft_base")
    .circle(shaft_radius)
    .extrude(shaft_length)
)

# Peripheral groove cut as a pocket
groove = (
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=groove_z_offset)
    .circle(base_radius - groove_width)
    .extrude(-groove_depth)
)
result = result.cut(groove)

# Chamfer lower surface edges
result = (
    result
    .faces("<Z")
    .edges()
    .chamfer(chamfer_distance)
)

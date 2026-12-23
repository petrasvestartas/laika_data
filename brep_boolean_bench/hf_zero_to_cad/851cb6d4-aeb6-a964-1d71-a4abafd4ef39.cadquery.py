import cadquery as cq

overall_length = 80.0
body_width = 30.0
body_height = 20.0
shoulder_width = 45.0
shoulder_height = 35.0
rib_width = 4.0
rib_height = 10.0
rib_spacing = 12.0
rib_count = 3
rib_depth = 3.0
hole_diameter = 12.0
hole_depth = 40.0
fillet_radius = 0.5
chamfer_distance = 0.8

# Base extrusion with stepped shoulder using a composite polyline sketch
base = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (0, body_height),
        (body_width, body_height),
        (body_width, shoulder_height),
        (shoulder_width, shoulder_height),
        (shoulder_width, 0),
    ])
    .close()
    .extrude(overall_length)
)

# Chamfer outer vertical edges before filleting
result = base.edges().chamfer(chamfer_distance)

# Apply modest fillet on all edges for safety and stress relief
result = result.edges().fillet(fillet_radius)

# Blind hole on top surface centered over the main body region
hole_offset_x = (body_width - shoulder_width) / 2.0
hole_offset_y = (body_height - shoulder_height) / 2.0
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(hole_offset_x, hole_offset_y)
    .circle(hole_diameter / 2.0)
    .cutBlind(hole_depth)
)

# Add ribbed pattern by cutting pockets into the outer shoulder side (+X face)
for i in range(rib_count):
    z_position = -shoulder_height / 2.0 + rib_spacing / 2.0 + i * rib_spacing
    result = (
        result.faces(">X")
        .workplane()
        .center(0, z_position)
        .rect(rib_width, rib_height)
        .cutBlind(rib_depth)
    )

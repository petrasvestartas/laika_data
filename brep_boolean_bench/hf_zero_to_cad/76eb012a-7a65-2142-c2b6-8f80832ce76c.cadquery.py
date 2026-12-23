import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 40.0
plate_thickness = 6.0
gusset_height = 12.0
gusset_thickness = 8.0
hole_diameter = 8.0
hole_spacing_x = 50.0
hole_spacing_y = 20.0
edge_clearance = 6.0
chamfer_size = 3.0
rib_height = 3.0
rib_width = 6.0
rib_spacing = 20.0

# Base profile with stepped gusset outline (non‑trivial closed sketch)
profile = (
    cq.Workplane("XY")
    .moveTo(-plate_length/2, -plate_width/2)
    .lineTo(plate_length/2, -plate_width/2)
    .lineTo(plate_length/2, plate_width/2 - gusset_height)
    .lineTo(plate_length/2 - gusset_thickness, plate_width/2)
    .lineTo(-plate_length/2, plate_width/2)
    .close()
)

# Extrude base plate
result = profile.extrude(plate_thickness)

# Apply chamfer to vertical edges only
result = result.edges("|Z").chamfer(chamfer_size)

# Recessed gusset pocket on top surface (step removal)
# Define pocket shape matching the stepped region
pocket = (
    cq.Workplane("XY", origin=(0, 0, plate_thickness))
    .moveTo(-plate_length/2 + edge_clearance, plate_width/2 - gusset_height)
    .lineTo(plate_length/2 - edge_clearance, plate_width/2 - gusset_height)
    .lineTo(plate_length/2 - edge_clearance - gusset_thickness, plate_width/2 - edge_clearance)
    .lineTo(-plate_length/2 + edge_clearance, plate_width/2 - edge_clearance)
    .close()
)
result = result.cut(pocket.extrude(gusset_height))

# Add four M8 threaded hole pattern (through‑hole with clearance)
hole_pattern = (
    cq.Workplane("XY")
    .center(-hole_spacing_x/2, -hole_spacing_y/2)
    .rect(hole_spacing_x, hole_spacing_y)
    .vertices()
    .circle(hole_diameter/2 + 1.0)
    .extrude(plate_thickness + 2.0)
)
result = result.cut(hole_pattern)

# Add reinforcing ribs on top surface (parallel to length)
rib_count = int((plate_length - 2*edge_clearance) // rib_spacing)
for i in range(rib_count):
    x_center = -plate_length/2 + edge_clearance + rib_spacing/2 + i * rib_spacing
    rib = (
        cq.Workplane("XY", origin=(x_center, 0, plate_thickness))
        .rect(rib_width, plate_width - 2*edge_clearance)
        .extrude(rib_height)
    )
    result = result.union(rib)

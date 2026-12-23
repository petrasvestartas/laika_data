import cadquery as cq

# Dimensions (max 100 units)
panel_width = 80.0
panel_height = 100.0
panel_thickness = 5.0
central_cutout_diameter = 30.0
clearance_hole_diameter = 2.0
clearance_hole_spacing_x = 20.0
clearance_hole_spacing_y = 25.0
connector_hole_diameter = 3.0
connector_hole_count = 5
connector_hole_spacing = 15.0
connector_hole_offset_from_edge = 10.0
rib_width = 10.0
rib_thickness = 2.0
chamfer_size = 0.8

# Base plate
base = (
    cq.Workplane("XY")
    .rect(panel_width, panel_height)
    .extrude(panel_thickness)
)

# Central cutout (through)
base = (
    base.faces('>Z')
    .workplane()
    .circle(central_cutout_diameter / 2)
    .cutBlind(-panel_thickness)
)

# Clearance holes (8 total, 2 rows of 4)
first_row_y = panel_height / 4
second_row_y = -panel_height / 4
first_row_start_x = -1.5 * clearance_hole_spacing_x
second_row_start_x = -1.5 * clearance_hole_spacing_x

for i in range(4):
    x_offset = first_row_start_x + i * clearance_hole_spacing_x
    base = (
        base.faces('>Z')
        .workplane()
        .center(x_offset, first_row_y)
        .hole(clearance_hole_diameter)
    )
    x_offset = second_row_start_x + i * clearance_hole_spacing_x
    base = (
        base.faces('>Z')
        .workplane()
        .center(x_offset, second_row_y)
        .hole(clearance_hole_diameter)
    )

# Linear connector holes along bottom edge
connector_y = -panel_height / 2 + connector_hole_offset_from_edge
connector_start_x = -((connector_hole_count - 1) * connector_hole_spacing) / 2
for i in range(connector_hole_count):
    x_offset = connector_start_x + i * connector_hole_spacing
    base = (
        base.faces('>Z')
        .workplane()
        .center(x_offset, connector_y)
        .hole(connector_hole_diameter)
    )

# Backside rib (adds stiffness)
rib = (
    cq.Workplane("XY")
    .rect(rib_width, panel_height)
    .extrude(rib_thickness)
    .translate((0, 0, -rib_thickness))
)

# Combine plate and rib
result = base.union(rib)

# Apply chamfer to outer vertical edges
result = result.edges("|Z").chamfer(chamfer_size)

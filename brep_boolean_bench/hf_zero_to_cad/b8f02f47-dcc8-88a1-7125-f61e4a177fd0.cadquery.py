import cadquery as cq

# Primary dimensions (max 100 units)
panel_width = 80.0
panel_height = 100.0
panel_thickness = 5.0
edge_fillet = 3.0

# Pocket dimensions
pocket_width = panel_width * 0.6
pocket_height = panel_height * 0.4
pocket_depth = 1.5

# Blind hole array parameters
blind_hole_diameter = 6.0
blind_hole_spacing = 12.0
blind_hole_count = 9
blind_hole_depth = 3.0

# Through connector hole grid parameters
connector_hole_diameter = 4.0
connector_hole_spacing = 20.0
connector_grid_rows = 2

# Rib (stiffening) parameters
rib_width = 5.0
rib_height = 2.0
rib_spacing = 15.0

# Base panel
result = cq.Workplane("XY").box(panel_width, panel_height, panel_thickness)

# Rounded outer edge
result = result.edges("|Z").fillet(edge_fillet)

# Central recessed pocket on front face
result = (
    result
    .faces(">Z")
    .workplane()
    .rect(pocket_width, pocket_height)
    .cutBlind(pocket_depth)
)

# Linear series of blind holes on front face, centered horizontally
start_x = -((blind_hole_count - 1) * blind_hole_spacing) / 2.0
for i in range(blind_hole_count):
    result = (
        result
        .faces(">Z")
        .workplane()
        .center(start_x + i * blind_hole_spacing, 0)
        .hole(blind_hole_diameter, blind_hole_depth)
    )

# Grid of through connector holes on back face
start_x_conn = -((connector_grid_rows - 1) * connector_hole_spacing) / 2.0
start_y_conn = -((connector_grid_rows - 1) * connector_hole_spacing) / 2.0
for i in range(connector_grid_rows):
    for j in range(connector_grid_rows):
        result = (
            result
            .faces("<Z")
            .workplane()
            .center(start_x_conn + i * connector_hole_spacing, start_y_conn + j * connector_hole_spacing)
            .hole(connector_hole_diameter)
        )

# Build ribs as a single solid on back side and union
rib_count = int((panel_width - rib_spacing) // rib_spacing)
rib_points = [(-panel_width/2 + rib_spacing/2 + i * rib_spacing, 0) for i in range(rib_count)]

ribs = (
    cq.Workplane("XY")
    .workplane(offset=-panel_thickness/2)
    .pushPoints(rib_points)
    .rect(rib_width, panel_height - 2 * rib_spacing)
    .extrude(rib_height)
)

result = result.union(ribs)

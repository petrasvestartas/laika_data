import cadquery as cq

panel_width = 80.0
panel_height = 40.0
panel_thickness = 2.0
rib_width = 10.0
rib_height = 1.0
central_pocket_width = 30.0
central_pocket_height = 15.0
hole_diameter = 3.2
holes_per_row = 7
hole_spacing_x = 8.0
hole_spacing_y = 12.0
fillet_radius = 0.2
connector_grid_rows = 3
connector_grid_cols = 3
connector_spacing = 15.0
connector_hole_diameter = 5.0

result = cq.Workplane('XY').rect(panel_width, panel_height).extrude(panel_thickness)
result = result.edges().fillet(fillet_radius)
result = result.faces('>Z').workplane().rect(rib_width, panel_height).extrude(rib_height)
result = result.faces('>Z').workplane().rect(central_pocket_width, central_pocket_height).cutBlind(-panel_thickness)

start_x = -((holes_per_row - 1) * hole_spacing_x) / 2.0
row_y_offsets = [-hole_spacing_y/2.0, hole_spacing_y/2.0]
points = []
for row_y in row_y_offsets:
    for i in range(holes_per_row):
        points.append((start_x + i * hole_spacing_x, row_y))
result = result.faces('>Z').workplane().pushPoints(points).hole(hole_diameter)

grid_start_x = panel_width/2 - (connector_grid_cols-1)*connector_spacing/2 - connector_spacing
grid_start_y = -panel_height/2 + (connector_grid_rows-1)*connector_spacing/2 + connector_spacing
connector_points = []
for i in range(connector_grid_cols):
    for j in range(connector_grid_rows):
        connector_points.append((grid_start_x + i*connector_spacing, grid_start_y + j*connector_spacing))
result = result.faces('>Z').workplane().pushPoints(connector_points).hole(connector_hole_diameter)

import cadquery as cq

plate_length = 100.0
plate_width = 80.0
plate_thickness = 10.0
rib_width = 20.0
rib_height = 8.0
hole_diameter = 6.0
hole_clearance = 1.0
grid_rows = 4
grid_cols = 4
edge_fillet = 0.5
chamfer_dist = 1.0
edge_margin = 12.0

result = cq.Workplane('XY').box(plate_length, plate_width, plate_thickness)

result = (
    result.faces('>Z')
    .workplane()
    .center(0, 0)
    .rect(plate_length, rib_width)
    .extrude(rib_height)
)

result = result.edges('|Z').chamfer(chamfer_dist)

result = result.faces('>Z').edges().fillet(edge_fillet)

spacing_x = (plate_length - 2 * edge_margin) / (grid_cols - 1)
spacing_y = (plate_width - 2 * edge_margin) / (grid_rows - 1)
points = []
for i in range(grid_cols):
    for j in range(grid_rows):
        x = -plate_length / 2 + edge_margin + i * spacing_x
        y = -plate_width / 2 + edge_margin + j * spacing_y
        points.append((x, y))

result = (
    result.faces('>Z')
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter + hole_clearance)
)

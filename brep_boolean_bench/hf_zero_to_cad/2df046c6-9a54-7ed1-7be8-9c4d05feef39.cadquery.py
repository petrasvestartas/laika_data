import cadquery as cq
plate_side = 80.0
plate_thick = 10.0
central_circle_dia = 20.0
hole_side_len = 6.0
hole_grid_spacing = 20.0
hole_grid_offset = 10.0
fillet_radius = 0.8
outer_chamfer = 1.0
base = (
    cq.Workplane("XY")
    .rect(plate_side, plate_side)
    .circle(central_circle_dia / 2)
    .extrude(plate_thick)
)
base = base.edges("|Z").chamfer(outer_chamfer)
num_x = int((plate_side - 2 * hole_grid_offset) // hole_grid_spacing) + 1
num_y = int((plate_side - 2 * hole_grid_offset) // hole_grid_spacing) + 1
points = []
for i in range(num_x):
    for j in range(num_y):
        x = -plate_side/2 + hole_grid_offset + i * hole_grid_spacing
        y = -plate_side/2 + hole_grid_offset + j * hole_grid_spacing
        points.append((x, y))
holes = (
    base
    .faces(">Z")
    .workplane()
    .pushPoints(points)
    .polygon(5, hole_side_len)
    .cutThruAll()
)
result = holes.edges("|Z").fillet(fillet_radius)

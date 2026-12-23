import cadquery as cq, math

base_length = 80.0
base_width = 60.0
base_thickness = 5.0
frame_border = 5.0
frame_height = 8.0
hole_diameter = 4.0
csk_angle = 90.0
fillet_radius = 2.0
chamfer_distance = 0.5
hole_grid_rows = 4
hole_grid_cols = 4
inner_length = base_length - 2 * frame_border
inner_width = base_width - 2 * frame_border
spacing_x = inner_length / (hole_grid_cols + 1)
spacing_y = inner_width / (hole_grid_rows + 1)
points = [
    ((i - (hole_grid_cols + 1) / 2) * spacing_x, (j - (hole_grid_rows + 1) / 2) * spacing_y)
    for i in range(1, hole_grid_cols + 1)
    for j in range(1, hole_grid_rows + 1)
]

result = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .faces('>Z')
    .workplane()
    .rect(base_length, base_width)
    .extrude(frame_height)
    .faces('>Z')
    .workplane()
    .rect(inner_length, inner_width)
    .cutBlind(-frame_height)
    .faces('>Z')
    .workplane()
    .pushPoints(points)
    .cskHole(hole_diameter, frame_height, csk_angle)
    .edges('>Z')
    .fillet(fillet_radius)
    .faces('<Z')
    .edges()
    .chamfer(chamfer_distance)
)

import cadquery as cq

# Dimensions (max 100 units)
base_length = 80.0
base_width = 60.0
base_thickness = 5.0
frame_height = 10.0
frame_thickness = 4.0
outer_fillet = 2.0
inner_fillet = 1.5
chamfer_top = 0.5
hole_diameter = 3.0
hole_margin = 5.0
# compute inner area dimensions for hole placement
inner_len = base_length - 2 * frame_thickness - 2 * hole_margin
inner_wid = base_width - 2 * frame_thickness - 2 * hole_margin
# spacing for a 3x2 grid within inner area
hole_spacing_x = inner_len / 2
hole_spacing_y = inner_wid / 1
# generate grid points for six holes (3 columns, 2 rows)
points = []
for i in range(3):
    for j in range(2):
        x = -inner_len/2 + i * hole_spacing_x
        y = -inner_wid/2 + j * hole_spacing_y
        points.append((x, y))

result = (
    cq.Workplane('XY')
    # Base plate
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges('|Z').fillet(outer_fillet)
    # Raise frame on top of base
    .faces('>Z')
    .workplane()
    .box(base_length, base_width, frame_height, centered=(True, True, False), combine=True)
    # Cut inner cavity to form the frame wall
    .faces('>Z')
    .workplane()
    .rect(base_length - 2 * frame_thickness, base_width - 2 * frame_thickness)
    .cutBlind(-frame_height)
    # Fillet inner vertical edges of the frame
    .edges('|Z').fillet(inner_fillet)
    # Chamfer top outer edges
    .edges('>Z').chamfer(chamfer_top)
    # Drill six M3 holes evenly spaced within the inner area
    .faces('>Z')
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)

import cadquery as cq

base_length = 80.0
base_width = 60.0
base_thickness = 5.0
rib_height = 3.0
rib_offset = 5.0
rib_chamfer = 0.5
screw_diameter = 3.0
csk_diameter = 6.0
csk_angle = 82.0
hole_depth = 4.0
rows = 3
cols = 3

inner_length = base_length - 2 * rib_offset
inner_width = base_width - 2 * rib_offset

# generate grid points centered in inner area
points = []
for i in range(rows):
    for j in range(cols):
        x = -inner_length/2 + (j + 1) * inner_length / (cols + 1)
        y = -inner_width/2 + (i + 1) * inner_width / (rows + 1)
        points.append((x, y))

result = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .faces('>Z')
    .workplane()
    .rect(base_length, base_width)
    .extrude(rib_height)
    .faces('>Z')
    .workplane(offset=-rib_height)
    .rect(inner_length, inner_width)
    .cutBlind(-rib_height)
    .edges('>Z')
    .chamfer(rib_chamfer)
    .faces('>Z')
    .workplane(offset=rib_height)
    .pushPoints(points)
    .cskHole(screw_diameter, csk_diameter, csk_angle, hole_depth)
)

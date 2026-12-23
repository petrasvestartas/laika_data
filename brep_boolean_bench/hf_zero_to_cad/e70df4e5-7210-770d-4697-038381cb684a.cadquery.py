import cadquery as cq

chute_length = 80.0
chute_width = 40.0
chute_height = 30.0
wall_thickness = 2.0
rib_depth = 1.5
rib_height = 6.0
rib_spacing = 4.0
chamfer_size = 1.5
num_ribs = 3

points = [(0, 0), (chute_height, 0), (chute_height, chute_width)]
current_y = chute_height
for i in range(num_ribs):
    # outward bulge
    points.append((current_y, chute_width + rib_depth))
    current_y -= rib_height
    points.append((current_y, chute_width + rib_depth))
    points.append((current_y, chute_width))
    current_y -= rib_spacing
# finish at bottom right
points.append((0, chute_width))
# close will return to (0,0)

profile = cq.Workplane('YZ').polyline(points).close()

result = (
    profile
    .extrude(chute_length)
    .shell(-wall_thickness)
    .faces('>X')
    .edges()
    .chamfer(chamfer_size)
)

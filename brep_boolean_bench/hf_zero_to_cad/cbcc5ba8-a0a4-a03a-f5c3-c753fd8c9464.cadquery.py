import cadquery as cq
BS = cq.selectors.BoxSelector
# Dimensions
manifold_length = 80.0
manifold_width = 40.0
manifold_height = 15.0
wall_thickness = 3.0
port_diameter = 6.0
port_spacing = 12.0
port_count = 4
mount_hole_diameter = 5.0
mount_hole_offset = 8.0
rib_height = 2.0
rib_width = 5.0
chamfer_distance = 1.0
# Base block (manifold body)
base = cq.Workplane("XY").box(manifold_length, manifold_width, manifold_height, (True, True, False))
# Internal cavity (subtract core to create wall thickness)
inner = cq.Workplane("XY", (0, 0, wall_thickness)).box(manifold_length-2*wall_thickness, manifold_width-2*wall_thickness, manifold_height-wall_thickness, (True, True, False))
body = base.cut(inner)
# Add cooling ports (cylindrical holes through wall)
port_start_x = -manifold_length/2 + wall_thickness + port_spacing/2
ports = []
for i in range(port_count):
    x = port_start_x + i*port_spacing
    ports.append((x, 0))
body = (
    body
    .faces("<Z")
    .workplane()
    .pushPoints(ports)
    .hole(port_diameter)
)
# Add mounting holes on side faces
mhx = manifold_length/2 - mount_hole_offset
mhy = manifold_width/2 - mount_hole_offset
mount_points = [(mhx, mhy), (-mhx, mhy), (-mhx, -mhy), (mhx, -mhy)]
body = (
    body
    .faces("<Y")
    .workplane()
    .pushPoints(mount_points)
    .hole(mount_hole_diameter)
)
# Add reinforcing rib on bottom side
rib = (
    cq.Workplane("XY", (0, 0, wall_thickness))
    .box(manifold_length-2*wall_thickness, rib_width, rib_height, (True, True, False))
)
body = body.union(rib)
# Apply beveled edge (chamfer) on all vertical edges
body = (
    body
    .edges("|Z")
    .chamfer(chamfer_distance)
)
result = body
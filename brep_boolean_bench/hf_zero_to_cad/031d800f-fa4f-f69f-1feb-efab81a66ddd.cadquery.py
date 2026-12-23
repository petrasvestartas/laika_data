import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 80.0
plate_thickness = 8.0
central_hole_diameter = 20.0
mount_hole_padding = 12.0
cbore_radius = 2.5
cbore_outer_radius = 5.0
cbore_depth = 2.0
chamfer_size = 0.8
rib_height = 2.0
rib_size = 12.0
rib_spacing = 18.0
rib_margin = rib_size

# Base plate with central hole and counterbore corner holes
base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
    .faces(">Z")
    .workplane()
    .hole(central_hole_diameter)
    .faces(">Z")
    .workplane()
    .rect(plate_length - mount_hole_padding, plate_width - mount_hole_padding, forConstruction=True)
    .vertices()
    .cboreHole(cbore_radius, cbore_outer_radius, cbore_depth)
    .edges("|Z")
    .chamfer(chamfer_size)
)

# Rib grid points
x_vals = []
cur = -plate_length/2 + rib_margin
while cur <= plate_length/2 - rib_margin:
    x_vals.append(cur)
    cur += rib_spacing

y_vals = []
cur = -plate_width/2 + rib_margin
while cur <= plate_width/2 - rib_margin:
    y_vals.append(cur)
    cur += rib_spacing

rib_points = [(x, y) for x in x_vals for y in y_vals]

# Diamond rib profile
half = rib_size/2.0
rib_profile = [(0, half), (half, 0), (0, -half), (-half, 0)]

# Single rib solid at origin
single_rib = (
    cq.Workplane("XY")
    .polyline(rib_profile)
    .close()
    .extrude(rib_height)
)

# Assemble ribs on top surface
ribs = None
for pt in rib_points:
    rib_instance = single_rib.translate((pt[0], pt[1], plate_thickness))
    if ribs is None:
        ribs = rib_instance
    else:
        ribs = ribs.union(rib_instance)

result = base.union(ribs)

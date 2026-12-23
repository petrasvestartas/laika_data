import cadquery as cq

flange_length = 80.0
flange_width = 60.0
flange_thickness = 8.0
chamfer_size = 0.8
pocket_margin = 6.0
pocket_depth = 4.0
pocket_corner_radius = 2.0
hole_diameter = 4.0
hole_spacing_x = 20.0
hole_spacing_y = 20.0
hole_rows = 2
hole_columns = 3
rib_thickness = 4.0
rib_height = 2.0
rib_offset = 10.0
fillet_radius = 1.0

tab_length = 20.0
tab_thickness = flange_thickness
tab_width = 15.0

# Base flange plate
base = (
    cq.Workplane("XY")
    .rect(flange_length, flange_width)
    .extrude(flange_thickness)
)
base = (
    base.faces(">Z")
    .edges()
    .chamfer(chamfer_size)
)
# Horizontal rib on underside (extrude downward)
rib_h = (
    base.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .rect(flange_length - 2 * rib_offset, rib_thickness)
    .extrude(-rib_height)
)
# Vertical rib intersecting the horizontal rib (also downward)
rib_v = (
    rib_h.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rib_thickness, flange_width - 2 * rib_offset)
    .extrude(-rib_height)
)
result = base.union(rib_h).union(rib_v)
# Recessed pocket on top face
pocket_width = flange_length - 2 * pocket_margin
pocket_height = flange_width - 2 * pocket_margin
pocket_sketch = (
    cq.Sketch()
    .rect(pocket_width, pocket_height)
    .vertices().fillet(pocket_corner_radius)
)
result = (
    result.faces(">Z")
    .workplane()
    .placeSketch(pocket_sketch)
    .cutBlind(pocket_depth)
)
# Linear hole pattern on top face (grid)
start_x = - (hole_columns - 1) * hole_spacing_x / 2
start_y = - (hole_rows - 1) * hole_spacing_y / 2
points = []
for i in range(hole_columns):
    for j in range(hole_rows):
        points.append((start_x + i * hole_spacing_x, start_y + j * hole_spacing_y))
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)
# Add mounting tab on +Y side with sufficient overlap for fusion
y_center = flange_width / 2 + tab_thickness / 2 - 1.0
tab = (
    cq.Workplane("XY")
    .box(tab_length, tab_thickness, tab_width)
    .translate((0, y_center, flange_thickness / 2))
)
result = result.union(tab)
# Chamfer edges of the tab for safety
result = (
    result.faces(">Y")
    .edges()
    .chamfer(chamfer_size / 2)
)

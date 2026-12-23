import cadquery as cq

bracket_length = 80.0
bracket_width = 30.0
thickness = 5.0
nose_radius = 10.0
rib_height = 2.0
rib_width = 20.0
rib_thickness = 3.0
hole_diameter = 5.5
hole_spacing_x = 40.0
hole_spacing_y = 15.0
edge_margin = 8.0
chamfer_dist = 0.8
overlap = 1.5

rect_length = bracket_length - nose_radius
rect = (
    cq.Workplane("XY")
    .rect(rect_length, bracket_width)
    .extrude(thickness)
)
# Cylinder overlapping rectangle for rounded nose
cyl_center_x = (rect_length / 2) + nose_radius - overlap
cyl = (
    cq.Workplane("XY")
    .center(cyl_center_x, 0)
    .circle(nose_radius)
    .extrude(thickness)
)
result = rect.union(cyl)

left_x = -rect_length / 2
h1x = left_x + edge_margin + hole_spacing_x / 2
h2x = h1x + hole_spacing_x
h_y = edge_margin + hole_spacing_y / 2
hole_positions = [(h1x, h_y), (h1x, -h_y), (h2x, h_y), (h2x, -h_y)]
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

rib_center_x = left_x + edge_margin + rib_width / 2
result = (
    result
    .faces(">Z")
    .workplane()
    .center(rib_center_x, 0)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

result = result.edges("|Z").chamfer(chamfer_dist)

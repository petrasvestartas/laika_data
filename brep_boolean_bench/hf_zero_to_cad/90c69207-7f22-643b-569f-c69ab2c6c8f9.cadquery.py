import cadquery as cq
overall_width = 80.0
overall_height = 30.0
thickness = 5.0
central_hole_diameter = 12.0
relief_width = 6.0
rib_width = 4.0
rib_spacing = 10.0
rib_depth = 2.0
chamfer_dist = 0.5
outer_sketch = cq.Sketch().rect(overall_width, overall_height)
result = cq.Workplane("XY").placeSketch(outer_sketch).extrude(thickness)
result = result.faces(">Z").workplane().hole(central_hole_diameter)
relief_sketch = cq.Sketch().rect(overall_width - 2*relief_width, overall_height - 2*relief_width)
result = result.faces(">Z").workplane().placeSketch(relief_sketch).cutBlind(thickness)
num_ribs = int((overall_height - 2*relief_width) // rib_spacing) + 1
for i in range(num_ribs):
    y_pos = -overall_height/2 + relief_width + i * rib_spacing
    result = result.faces(">Z").workplane().center(0, y_pos).rect(rib_width, rib_depth).cutBlind(rib_depth)
result = result.edges("|Z").chamfer(chamfer_dist)

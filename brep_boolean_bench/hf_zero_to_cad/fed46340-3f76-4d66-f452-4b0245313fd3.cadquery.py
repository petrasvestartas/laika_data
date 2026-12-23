import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
corner_radius = 5.0
pocket_diameter = 30.0
pocket_offset_x = 15.0
pocket_offset_y = -10.0
pocket_depth = 3.0
chamfer_size = 1.0
hole_diameter = 5.0
hole_margin = 10.0
rib_width = 6.0
rib_height = 2.0
rib_offset = 12.0

base_sketch = cq.Sketch().rect(plate_length, plate_width).vertices().fillet(corner_radius)
result = cq.Workplane("XY").placeSketch(base_sketch).extrude(plate_thickness)

pocket_sketch = cq.Sketch().circle(pocket_diameter / 2.0)
result = result.faces(">Z").workplane().center(pocket_offset_x, pocket_offset_y).placeSketch(pocket_sketch).cutBlind(-pocket_depth)

hole_positions = [
    (hole_margin, hole_margin),
    (-hole_margin, hole_margin),
    (-hole_margin, -hole_margin),
    (hole_margin, -hole_margin)
]
for x, y in hole_positions:
    result = result.faces(">Z").workplane().center(x, y).hole(hole_diameter)

inner_length = plate_length - 2 * rib_offset
rib_profile = cq.Sketch().rect(rib_width, inner_length)
rib1 = cq.Workplane("XY").placeSketch(rib_profile).extrude(-rib_height).translate((-(plate_width / 2) + rib_width / 2, 0, 0))
rib2 = cq.Workplane("XY").placeSketch(rib_profile).extrude(-rib_height).translate(((plate_width / 2) - rib_width / 2, 0, 0))
result = result.union(rib1).union(rib2)

result = result.edges("|Z").chamfer(chamfer_size)

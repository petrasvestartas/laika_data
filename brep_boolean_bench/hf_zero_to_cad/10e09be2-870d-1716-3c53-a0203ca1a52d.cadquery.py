import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
slot_length = 40.0
slot_width = 15.0
fillet_radius = 2.0
rib_width = 10.0
rib_height = 7.0
rib_cut_radius = 3.0
hole_diameter = 4.0
countersink_diameter = 7.0
countersink_angle = 82.0
hole_depth = 4.0
hole_rows = 4
hole_cols = 5
margin = 10.0

spacing_x = (plate_length - 2 * margin) / (hole_cols - 1) if hole_cols > 1 else 0
spacing_y = (plate_width - 2 * margin) / (hole_rows - 1) if hole_rows > 1 else 0

# Base plate
base = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_thickness)

# Slot cut (through)
slot = cq.Workplane("XY").rect(slot_length, slot_width).extrude(plate_thickness + 0.1)
base = base.cut(slot)

# Edge fillet on outer vertical edges of base plate
base = base.edges("|Z").fillet(fillet_radius)

# Reinforcement rib using a composite sketch (rectangle)
sketch = cq.Sketch().rect(plate_length, rib_width)
rib = (
    cq.Workplane("XY")
    .placeSketch(sketch)
    .extrude(rib_height)
    .translate((0, 0, plate_thickness))
)
# Cut circular lightening hole in rib
rib = rib.cut(cq.Workplane("XY").circle(rib_cut_radius).extrude(rib_height + 1))
base = base.union(rib)

# Blind countersunk hole grid on top surface
result = (
    base.faces(">Z")
    .workplane()
    .center(-plate_length/2 + margin, -plate_width/2 + margin)
    .rarray(spacing_x, spacing_y, hole_cols, hole_rows)
    .cskHole(hole_diameter, countersink_diameter, countersink_angle, depth=hole_depth)
)

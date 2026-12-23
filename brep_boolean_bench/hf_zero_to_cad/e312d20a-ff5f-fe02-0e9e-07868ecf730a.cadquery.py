import cadquery as cq

plate_length = 80.0
plate_width = 50.0
plate_thickness = 8.0
tab_height = 15.0
tab_width = 30.0
rib_width = 4.0
rib_height = 6.0
rib_spacing = 12.0
hole_diameter = 6.0
countersink_diameter = 10.0
countersink_angle = 82.0
fillet_radius = 2.0
hole_spacing = 15.0
rib_count = int((plate_width - 2 * rib_spacing) // rib_spacing)

base_sketch = (
    cq.Workplane("XY")
    .moveTo(-plate_width / 2, -plate_length / 2)
    .lineTo(plate_width / 2, -plate_length / 2)
    .lineTo(plate_width / 2, plate_length / 2 - tab_height)
    .lineTo(tab_width / 2, plate_length / 2 - tab_height)
    .lineTo(tab_width / 2, plate_length / 2)
    .lineTo(-tab_width / 2, plate_length / 2)
    .lineTo(-tab_width / 2, plate_length / 2 - tab_height)
    .lineTo(-plate_width / 2, plate_length / 2 - tab_height)
    .close()
)

base_plate = base_sketch.extrude(plate_thickness)

rib_pattern = (
    base_plate.faces("<Z").workplane()
    .rect(rib_width, rib_height)
    .rarray(rib_spacing, 0, rib_count, 1)
    .extrude(-rib_height)
)

bracket_body = base_plate.union(rib_pattern)

bracket_holes = (
    bracket_body.faces(">Z").workplane()
    .rarray(hole_spacing, 0, 5, 1)
    .cskHole(hole_diameter, countersink_diameter, countersink_angle, depth=plate_thickness)
)

bracket_fillet = bracket_holes.edges().fillet(fillet_radius)

result = bracket_fillet
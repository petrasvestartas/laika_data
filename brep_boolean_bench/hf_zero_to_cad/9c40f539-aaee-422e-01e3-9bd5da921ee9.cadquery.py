import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 60.0
plate_thickness = 8.0
edge_clearance = 12.0
hole_diameter = 3.0
tab_length = 30.0
tab_width = 20.0
chamfer_size = 1.0

half_length = plate_length / 2.0
half_width = plate_width / 2.0
tab_half_width = tab_width / 2.0

usable_length = plate_length - 2 * edge_clearance
usable_width = plate_width - 2 * edge_clearance
spacing_x = usable_length / 3.0
spacing_y = usable_width / 2.0

profile = (
    cq.Workplane("XY")
    .polyline([
        (-half_length, -half_width),
        (half_length, -half_width),
        (half_length, half_width - tab_half_width),
        (half_length + tab_length, half_width - tab_half_width),
        (half_length + tab_length, half_width + tab_half_width),
        (half_length, half_width + tab_half_width),
        (half_length, half_width),
        (-half_length, half_width)
    ])
    .close()
    .extrude(plate_thickness)
)

result = (
    profile
    .faces(">Z")
    .workplane()
    .rarray(spacing_x, spacing_y, 4, 2)
    .hole(hole_diameter)
    .edges("|Z")
    .chamfer(chamfer_size)
)

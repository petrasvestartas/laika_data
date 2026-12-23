import cadquery as cq

plate_length = 80.0
plate_depth = 40.0
plate_thickness = 8.0
slope_height = 20.0
slope_length = 30.0
rib_height = 6.0
rib_width = 10.0
rib_depth = 30.0
rib_spacing = 25.0
set_screw_hole_diameter = 4.0
chamfer_size = 1.0

# Base plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_depth)
    .extrude(plate_thickness)
)

# Sloped front cut
slope = (
    result.faces(">Y")
    .workplane()
    .center(-plate_length/2 + slope_length/2, 0)
    .polyline([
        (-slope_length/2, -plate_thickness/2),
        (slope_length/2, -plate_thickness/2),
        (-slope_length/2, slope_height - plate_thickness/2)
    ])
    .close()
    .extrude(-plate_thickness)
)
result = result.cut(slope)

# Ribs on top surface
rib = (
    cq.Workplane("XY")
    .rect(rib_width, rib_depth)
    .extrude(rib_height)
)
for offset in [-rib_spacing, 0, rib_spacing]:
    rib_instance = rib.translate((offset, 0, plate_thickness))
    result = result.union(rib_instance)

# Set screw tapped hole on top surface
result = (
    result.faces(">Z")
    .workplane()
    .hole(set_screw_hole_diameter)
)

# Chamfer edges for safety
result = result.edges("|Z").chamfer(chamfer_size)

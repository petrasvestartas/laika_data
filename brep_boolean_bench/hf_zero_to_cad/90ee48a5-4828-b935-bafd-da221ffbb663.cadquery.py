import cadquery as cq

# Parameters
length = 80.0
width = 40.0
thickness = 8.0
slot_width = 12.0
slot_throat = 6.0
slot_depth = width - 2 * thickness
hole_diameter = 8.0
counterbore_diameter = 14.0
counterbore_depth = 3.0
chamfer_distance = 1.0
rib_thickness = 4.0
rib_height = thickness + 2.0
hole_offset_x = length / 2 - thickness * 2.0
hole_spacing_y = width / 4.0

# Base plate with chamfered outer vertical edges
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
    .edges("|Z")
    .chamfer(chamfer_distance)
)

# T-slot profile using polyline (wide opening then narrow throat)
slot_open_len = slot_depth - slot_throat
x0 = -length / 2
points = [
    (x0, -slot_width / 2),
    (x0 + slot_open_len, -slot_width / 2),
    (x0 + slot_open_len, -slot_throat / 2),
    (x0 + slot_depth, -slot_throat / 2),
    (x0 + slot_depth, slot_throat / 2),
    (x0 + slot_open_len, slot_throat / 2),
    (x0 + slot_open_len, slot_width / 2),
    (x0, slot_width / 2),
]
slot_profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(thickness)
)
result = result.cut(slot_profile)

# Counterbored holes (three, aligned vertically)
hole_points = [
    (hole_offset_x, -hole_spacing_y),
    (hole_offset_x, 0),
    (hole_offset_x, hole_spacing_y),
]
result = (
    result.faces('>Z')
    .workplane()
    .pushPoints(hole_points)
    .cboreHole(hole_diameter, counterbore_diameter, counterbore_depth)
)

# Stiffening ribs on the rear face (negative X side)
rib1 = (
    cq.Workplane("XY")
    .center(-length / 4, 0)
    .rect(rib_thickness, width - 2 * thickness)
    .extrude(rib_height)
)
rib2 = (
    cq.Workplane("XY")
    .center(length / 4, 0)
    .rect(rib_thickness, width - 2 * thickness)
    .extrude(rib_height)
)
result = result.union(rib1).union(rib2)

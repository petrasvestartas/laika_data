import cadquery as cq

# Scaled parameters (100 units = 10 cm)
cap_height = 40.0
cone_top_radius = 5.0
cone_top_height = 8.0
cone_base_radius = 20.0
cone_height = 30.0
flange_radius = 30.0
flange_thickness = 4.0
hole_diameter = 8.0
chamfer_distance = 0.3
boss_radius = 6.0
boss_height = 10.0
slot_width = 2.0
slot_length = 20.0
slot_depth = 2.0
slot_count = 6
mount_hole_diameter = 4.0
mount_hole_depth = 5.0
mount_hole_count = 8

# Build the 2D profile using a polyline
profile_points = [
    (0, 0),
    (cone_top_radius, cone_top_height),
    (cone_base_radius, cone_height),
    (flange_radius, cone_height),
    (flange_radius, cone_height - flange_thickness),
    (0, cone_height - flange_thickness),
]

# Revolve the profile around Z axis
result = (
    cq.Workplane("XZ")
    .polyline(profile_points)
    .close()
    .revolve()
)

# Chamfer all sharp edges
result = result.edges().chamfer(chamfer_distance)

# Central through hole
result = result.faces(">Z").workplane().hole(hole_diameter)

# Patterned slots on the flange face (normal +Z)
result = (
    result.faces(">Z")
    .workplane()
    .polarArray(0, 0, flange_radius / 2, slot_count)
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# External boss on the same flange face
result = (
    result.faces(">Z")
    .workplane()
    .center(0, 0)
    .circle(boss_radius)
    .extrude(boss_height)
)

# Mounting holes evenly distributed around the flange outer edge
result = (
    result.faces(">Z")
    .workplane()
    .polarArray(0, 0, flange_radius - 5, mount_hole_count)
    .hole(mount_hole_diameter, depth=mount_hole_depth)
)

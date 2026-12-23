import cadquery as cq

# Parameters
jaw_length = 80.0
jaw_base_width = 30.0
jaw_tip_width = 10.0
jaw_thickness = 10.0
mounting_width = 25.0
mounting_depth = 15.0
mounting_recess = 5.0
mounting_offset = 10.0
fillet_radius = 2.0
chamfer_distance = 1.0
lock_pin_diameter = 5.0
lock_pin_offset_from_tip = 20.0
rib_width = 5.0
rib_length = 30.0
rib_thickness = 3.0
rib_offset_y = 8.0

# Jaw profile: trapezoidal shape built on XY plane
profile_points = [
    (-jaw_length / 2, -jaw_base_width / 2),
    ( jaw_length / 2, -jaw_tip_width / 2),
    ( jaw_length / 2,  jaw_tip_width / 2),
    (-jaw_length / 2,  jaw_base_width / 2)
]
jaw = (
    cq.Workplane("XY")
    .polyline(profile_points)
    .close()
    .extrude(jaw_thickness)
)
# Fillet side edges
jaw = jaw.edges("|Z").fillet(fillet_radius)
# Chamfer tip face
jaw = jaw.edges(">X").chamfer(chamfer_distance)
# Recessed mounting pocket on back side
pocket_center_x = -jaw_length / 2 + mounting_offset + mounting_width / 2
mounting_pocket = (
    cq.Workplane("XY")
    .center(pocket_center_x, 0)
    .rect(mounting_width, mounting_depth)
    .extrude(-mounting_recess)
)
jaw = jaw.cut(mounting_pocket)
# Lock pin through hole on top surface
hole_center_x = jaw_length / 2 - lock_pin_offset_from_tip
jaw = (
    jaw.faces(">Z")
    .workplane()
    .center(hole_center_x, 0)
    .hole(lock_pin_diameter)
)
# Reinforcing underside rib
rib = (
    cq.Workplane("XY")
    .center(0, -jaw_base_width / 2 + rib_offset_y)
    .rect(rib_width, rib_length)
    .extrude(-rib_thickness)
)
result = jaw.union(rib)

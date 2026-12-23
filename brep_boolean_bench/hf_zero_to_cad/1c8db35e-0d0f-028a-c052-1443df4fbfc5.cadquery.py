import cadquery as cq

# Dimensions
horizontal_leg_length = 80.0
vertical_leg_length = 60.0
thickness = 8.0
extrude_height = 20.0
chamfer_distance = 1.0
slot_width = 6.0
slot_length = 40.0
slot_spacing = 15.0
number_of_slots = 3
mount_hole_diameter = 2.7
mount_hole_offset = 12.0
vertical_hole_offset = 15.0
pocket_width = 30.0
pocket_length = 30.0
pocket_depth = 5.0

# L‑shape cross‑section (closed polyline)
cross_section = [
    (0, 0),
    (horizontal_leg_length, 0),
    (horizontal_leg_length, thickness),
    (thickness, thickness),
    (thickness, vertical_leg_length),
    (0, vertical_leg_length),
    (0, 0),
]

# Base solid with chamfered edges
result = (
    cq.Workplane("XY")
    .polyline(cross_section)
    .close()
    .extrude(extrude_height)
    .edges()
    .chamfer(chamfer_distance)
)

# Mounting holes on horizontal leg (outer +Y face)
horizontal_face = result.faces(">Y").filter(lambda f: f.Center().x > thickness / 2)
result = (
    horizontal_face.workplane()
    .center(horizontal_leg_length / 2 - mount_hole_offset, extrude_height / 2)
    .hole(mount_hole_diameter)
)
result = (
    result
    .faces(">Y")
    .filter(lambda f: f.Center().x > thickness / 2)
    .workplane()
    .center(horizontal_leg_length / 2 + mount_hole_offset, extrude_height / 2)
    .hole(mount_hole_diameter)
)

# Mounting holes on vertical leg (outer +X face)
vertical_face = result.faces(">X").filter(lambda f: f.Center().y > thickness / 2)
result = (
    vertical_face.workplane()
    .center(thickness / 2, vertical_hole_offset)
    .hole(mount_hole_diameter)
)
result = (
    result
    .faces(">X")
    .filter(lambda f: f.Center().y > thickness / 2)
    .workplane()
    .center(thickness / 2, vertical_leg_length - vertical_hole_offset)
    .hole(mount_hole_diameter)
)

# Slots on vertical leg for heat dissipation (outer +X face)
slot_start_y = (vertical_leg_length - (number_of_slots - 1) * slot_spacing) / 2
result = (
    result
    .faces(">X")
    .filter(lambda f: f.Center().y > thickness / 2)
    .workplane()
    .center(thickness / 2, slot_start_y)
    .rarray(0, slot_spacing, 1, number_of_slots)
    .slot2D(slot_width, slot_length)
    .cutBlind(-extrude_height)
)

# Top pocket to reduce weight (top +Z face)
result = (
    result
    .faces(">Z")
    .workplane()
    .center(horizontal_leg_length / 2, vertical_leg_length / 2)
    .rect(pocket_width, pocket_length)
    .cutBlind(-pocket_depth)
)

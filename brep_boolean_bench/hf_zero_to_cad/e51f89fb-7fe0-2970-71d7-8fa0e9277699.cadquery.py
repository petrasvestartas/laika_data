import cadquery as cq

# Parameters
bracket_length = 80.0
bracket_height = 30.0
bracket_thickness = 8.0
gusset_extension = 20.0
gusset_mid_height = 20.0
hole_dia = 10.0
cbore_dia = 16.0
cbore_depth = 6.0
mount_hole_dia = 5.0
mount_hole_offset = 15.0
slot_width = 8.0
slot_depth = 6.0
chamfer_dist = 1.0
rib_thick = 3.0
rib_height = 4.0
rib_spacing = 15.0
rib_offset = 10.0

# Composite profile: rectangle with right‑hand gusset triangle
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(bracket_length, 0)
    .lineTo(bracket_length + gusset_extension, gusset_mid_height / 2)
    .lineTo(bracket_length, bracket_height)
    .lineTo(0, bracket_height)
    .close()
)

# Extrude and add chamfer to all edges for safety
bracket = profile.extrude(bracket_thickness).edges().chamfer(chamfer_dist)

# Counterbored M10 hole at centre of main panel front face
bracket = (
    bracket
    .faces(">Z")
    .workplane()
    .center(bracket_length / 2, bracket_height / 2)
    .cboreHole(hole_dia, cbore_dia, cbore_depth)
)

# Two M5 clearance holes spaced from ends
bracket = (
    bracket
    .faces(">Z")
    .workplane()
    .pushPoints([
        (mount_hole_offset, bracket_height / 2),
        (bracket_length - mount_hole_offset, bracket_height / 2),
    ])
    .hole(mount_hole_dia)
)

# Side clearance slots on the front face (cut through thickness)
slot_positions = [
    (bracket_length / 4, bracket_height / 2),
    (3 * bracket_length / 4, bracket_height / 2),
]
for pos in slot_positions:
    bracket = (
        bracket
        .faces(">Z")
        .workplane()
        .center(*pos)
        .rect(slot_width, slot_depth)
        .cutBlind(-bracket_thickness)
    )

# Reinforcing ribs on back face as cut pockets (material removal)
rib_count = int((bracket_length - 2 * rib_offset) / rib_spacing) + 1
for i in range(rib_count):
    x = rib_offset + i * rib_spacing
    bracket = (
        bracket
        .faces("<Z")
        .workplane()
        .center(x, bracket_height / 2)
        .rect(rib_thick, rib_height)
        .cutBlind(-bracket_thickness / 2)
    )

result = bracket

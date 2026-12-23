import cadquery as cq

body_width = 80
body_height = 30
thickness = 10
tab_width = 12
tab_height = 6
gusset_length = 15
gusset_height = 20
gusset_thickness = 3
slot_length = 50
slot_width = 8
counterbore_offset = 15
pilot_dia = 4
counterbore_dia = 8
counterbore_depth = 4
chamfer_size = 0.8

# Base profile with tab
base = (
    cq.Workplane("XY")
    .polyline([
        (-body_width / 2, -body_height / 2),
        (body_width / 2, -body_height / 2),
        (body_width / 2, body_height / 2),
        (body_width / 2 - tab_width, body_height / 2),
        (body_width / 2 - tab_width, body_height / 2 + tab_height),
        (-body_width / 2, body_height / 2 + tab_height),
    ])
    .close()
    .extrude(thickness)
)

# Side gusset on +X face
with_gusset = (
    base
    .faces(">X")
    .workplane()
    .center(0, body_height / 4)
    .polyline([
        (0, 0),
        (gusset_length, 0),
        (gusset_length, gusset_height),
    ])
    .close()
    .extrude(gusset_thickness)
)

# Crosswise slot through the top surface
with_slot = (
    with_gusset
    .faces(">Z")
    .workplane()
    .rect(slot_length, slot_width)
    .cutBlind(-thickness)
)

# Counterbore on top near left edge
with_counterbore = (
    with_slot
    .faces(">Z")
    .workplane()
    .center(-body_width / 2 + counterbore_offset, 0)
    .cboreHole(pilot_dia, counterbore_dia, counterbore_depth)
)

# Chamfer vertical edges
result = (
    with_counterbore
    .edges("|Z")
    .chamfer(chamfer_size)
)

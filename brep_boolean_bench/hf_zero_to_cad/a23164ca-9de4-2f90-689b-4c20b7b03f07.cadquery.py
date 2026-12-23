import cadquery as cq

# Dimensions (max 100 units)
outer_length = 80.0
outer_width = 50.0
outer_height = 20.0
wall_thickness = 2.0
base_thickness = 2.0
lid_thickness = 3.0
vent_slot_width = 2.0
vent_slot_height = 3.0
vent_rows = 4
vent_columns = 6
slot_width = 20.0
slot_height = 5.0
snap_tab_width = 5.0
snap_tab_depth = 0.8
chamfer_size = 0.5

inner_length = outer_length - 2 * wall_thickness
inner_width = outer_width - 2 * wall_thickness
inner_height = outer_height - wall_thickness - base_thickness

# Enclosure: outer box with hollow interior, top open, bottom thickness retained
enclosure = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, outer_height, centered=(True, True, False))
    # Remove interior material leaving wall thickness, keep bottom thickness
    .faces("<Z")
    .workplane(offset=base_thickness)
    .rect(inner_length, inner_width)
    .cutBlind(-(outer_height - wall_thickness - base_thickness))
)

# Vent grille on +X face
vent_y_spacing = (inner_width - vent_columns * vent_slot_width) / (vent_columns + 1)
vent_z_spacing = (inner_height - vent_rows * vent_slot_height) / (vent_rows + 1)

enclosure = (
    enclosure
    .faces(">X")
    .workplane(origin=(wall_thickness, 0, base_thickness), invert=False)
    .rect(vent_slot_width, vent_slot_height)
    .rarray(vent_y_spacing + vent_slot_width, vent_z_spacing + vent_slot_height,
            vent_columns, vent_rows)
    .cutBlind(-wall_thickness)
)

# Snap‑on lid with internal cavity, top slot, and snap tab
lid = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, lid_thickness, centered=(True, True, False))
    # Internal cavity for snap fit (clearance 0.2)
    .faces(">Z")
    .workplane()
    .rect(inner_length - 0.2, inner_width - 0.2)
    .cutBlind(-(lid_thickness - wall_thickness))
    # Central slot on top face
    .faces(">Z")
    .workplane()
    .rect(slot_width, slot_height)
    .cutBlind(-lid_thickness)
    # Snap tab on inner bottom face that intrudes into enclosure walls
    .faces("<Z")
    .workplane()
    .rect(snap_tab_width, snap_tab_width)
    .extrude(-snap_tab_depth)
    # Chamfer outer vertical edges for safety
    .edges("|Z")
    .chamfer(chamfer_size)
)

# Position lid overlapping the enclosure top wall for snap engagement
lid = lid.translate((0, 0, outer_height - wall_thickness/2))

# Combine enclosure and lid into a single solid
result = enclosure.union(lid)

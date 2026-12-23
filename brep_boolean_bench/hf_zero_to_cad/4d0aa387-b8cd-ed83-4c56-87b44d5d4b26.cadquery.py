import cadquery as cq

# Primary dimensions
case_width = 70.0
case_depth = 50.0
case_height = 20.0
wall_thickness = 1.5
bottom_fillet = 1.0
mount_hole_dia = 2.0
mount_hole_offset = 5.0
rib_width = 5.0
rib_height = 8.0
cover_thickness = 2.0
snap_groove_depth = 0.8
snap_groove_margin = 2.0

# Ventilation slot parameters
slot_width = 2.0
slot_length = 10.0
slot_depth = 1.5
slot_spacing_x = 8.0
slot_spacing_y = 12.0
slot_cols = 3
slot_rows = 2

# Base case solid with thin walls
case = (
    cq.Workplane('XY')
    .box(case_width, case_depth, case_height, centered=(True, True, False))
    .faces('>Z')
    .shell(-wall_thickness)
    .faces('<Z')
    .edges()
    .fillet(bottom_fillet)
)

# Internal rib for stiffness
rib = (
    cq.Workplane('XY')
    .box(rib_width, case_depth - 2 * wall_thickness, rib_height, centered=(True, False, False))
    .translate((0, 0, wall_thickness + rib_height / 2))
)
case = case.union(rib)

# Mounting holes on bottom face
hole_positions = [
    (-case_width/2 + mount_hole_offset, -case_depth/2 + mount_hole_offset),
    ( case_width/2 - mount_hole_offset, -case_depth/2 + mount_hole_offset),
    (-case_width/2 + mount_hole_offset,  case_depth/2 - mount_hole_offset),
    ( case_width/2 - mount_hole_offset,  case_depth/2 - mount_hole_offset)
]
case = (
    case
    .faces('<Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_dia)
)

# Ventilation slots on top surface
case = (
    case
    .faces('>Z')
    .workplane()
    .rect(slot_width, slot_length)
    .rarray(slot_spacing_x, slot_spacing_y, slot_cols, slot_rows)
    .cutBlind(-slot_depth)
)

# Snap‑on cover
inner_width = case_width - 2 * wall_thickness
inner_depth = case_depth - 2 * wall_thickness
cover = (
    cq.Workplane('XY')
    .box(case_width, case_depth, cover_thickness, centered=(True, True, False))
    .faces('>Z')
    .workplane(offset=-cover_thickness)
    .rect(inner_width - 2 * snap_groove_margin, inner_depth - 2 * snap_groove_margin)
    .cutBlind(-snap_groove_depth)
)

# Combine case and cover into a single solid
result = case.union(cover)

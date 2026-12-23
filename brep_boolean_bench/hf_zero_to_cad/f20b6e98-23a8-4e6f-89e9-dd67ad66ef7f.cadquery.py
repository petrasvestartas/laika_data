import cadquery as cq

# Primary dimensions (max 100 units)
bracket_length = 80.0  # base length (mm)
bracket_height = 60.0  # apex height (mm)
plate_thickness = 5.0   # sheet thickness (mm)
fillet_radius = 3.0    # outer edge fillet (mm)
clearance_hole_dia = 6.0
mount_hole_dia = 4.0
mount_hole_spacing = 30.0
mount_hole_offset = 10.0  # distance from base edge to hole line (mm)
slot_width = 8.0
slot_length = 20.0
inner_web_ratio = 0.3   # proportion of base length for internal web

# Triangular outer profile on XY plane
outer = (
    cq.Workplane('XY')
    .lineTo(bracket_length / 2, 0)
    .lineTo(0, bracket_height)
    .lineTo(-bracket_length / 2, 0)
    .close()
)

# Extrude and fillet outer shape
base = outer.extrude(plate_thickness).edges('|Z').fillet(fillet_radius)

# Clearance hole near apex (through all thickness)
base = (
    base
    .faces('>Z')
    .workplane()
    .center(0, bracket_height * 0.6)
    .hole(clearance_hole_dia)
)

# Rectangular slot centered on base edge, cut through thickness
base = (
    base
    .faces('<Z')
    .workplane()
    .center(0, -mount_hole_offset)
    .rect(slot_length, slot_width)
    .cutBlind(-plate_thickness)
)

# Two symmetric mounting holes on base edge
base = (
    base
    .faces('<Z')
    .workplane()
    .center(-mount_hole_spacing / 2, -mount_hole_offset)
    .hole(mount_hole_dia)
    .center(mount_hole_spacing, 0)
    .hole(mount_hole_dia)
)

# Internal reinforcing web (smaller triangle) centred, same apex
inner_base = bracket_length * inner_web_ratio
inner = (
    cq.Workplane('XY')
    .lineTo(inner_base / 2, 0)
    .lineTo(0, bracket_height)
    .lineTo(-inner_base / 2, 0)
    .close()
    .extrude(plate_thickness)
)

# Combine outer bracket with internal web
result = base.union(inner)

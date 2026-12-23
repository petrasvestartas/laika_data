import cadquery as cq

# Parameters
leg_vertical = 60.0
leg_horizontal = 40.0
thickness = 10.0
slot_width = 6.0
slot_height = 20.0
slot_offset = 4.0
countersink_diameter = 8.0
countersink_depth = 4.0
through_hole_diameter = 5.0
mount_hole_diameter = 5.0
mount_hole_spacing = 30.0
rib_width = 8.0
rib_height = 6.0
rib_spacing = 15.0
chamfer_size = 1.0
fillet_radius = 0.8
gusset_thick = 6.0
gusset_hole_dia = 4.0

# Base L‑shaped bracket profile (non‑trivial closed sketch)
bracket = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (0, leg_vertical),
        (thickness, leg_vertical),
        (thickness, thickness),
        (thickness + leg_horizontal, thickness),
        (thickness + leg_horizontal, 0),
    ])
    .close()
    .extrude(thickness)
    .edges("|Z")
    .chamfer(chamfer_size)
)

# Relieved slot cut on vertical leg
slot = (
    cq.Workplane("XY")
    .center(thickness/2 - slot_offset - slot_width/2, leg_vertical/2)
    .rect(slot_width, slot_height)
    .extrude(thickness)
)
bracket = bracket.cut(slot)

# Countersunk hole on horizontal leg near outer corner
bracket = (
    bracket.faces(">Z").workplane()
    .center(thickness + leg_horizontal/2, thickness/2)
    .cskHole(countersink_diameter, countersink_depth, through_hole_diameter)
)

# Pair of mounting holes on vertical leg, spaced vertically
bracket = (
    bracket.faces(">Z").workplane()
    .center(thickness/2, leg_vertical/2)
    .rarray(0, mount_hole_spacing, 1, 2)
    .hole(mount_hole_diameter)
)

# Gusset reinforcing inner corner with through hole
gusset = (
    cq.Workplane("XY")
    .center(thickness/2, thickness/2)
    .rect(gusset_thick, gusset_thick)
    .extrude(thickness)
    .faces(">Z").workplane()
    .center(0, 0)
    .hole(gusset_hole_dia)
)
bracket = bracket.union(gusset)

# Reinforcement ribs along horizontal leg
rib = (
    cq.Workplane("XY")
    .center(thickness/2, thickness/2)
    .rect(rib_width, rib_height)
    .extrude(thickness)
)
rib_count = int((leg_horizontal - rib_width) / rib_spacing) + 1
rib_array = rib
for i in range(1, rib_count):
    rib_array = rib_array.union(rib.translate((i * rib_spacing, 0, 0)))
bracket = bracket.union(rib_array)

# Final part
result = bracket

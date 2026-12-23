import cadquery as cq

# Parameters
bracket_length = 80.0
bracket_width = 30.0
bracket_thickness = 8.0
boss_length = 20.0
boss_width = 15.0
boss_extra_height = 5.0
hinge_slot_length = 12.0
hinge_slot_width = 6.0
set_screw_diameter = 4.0
set_screw_counterbore_diameter = 6.0
set_screw_counterbore_depth = 4.0
set_screw_depth = 12.0
fillet_radius = 1.0
chamfer_distance = 1.0
rib_width = 6.0
rib_thickness = 2.0
rib_height = bracket_thickness - 2.0
rib_count = 3
edge_margin = 5.0

# Base plate
base = (
    cq.Workplane("XY")
    .rect(bracket_length, bracket_width)
    .extrude(bracket_thickness)
)

# Boss extrusion on right side
boss = (
    base.faces(">Z").workplane()
    .center(bracket_length / 2 - boss_length / 2, 0)
    .rect(boss_length, boss_width)
    .extrude(boss_extra_height)
)

# Merge base and boss
assembly = base.union(boss)

# Fillet outer vertical edges of the combined part
assembly = assembly.edges("|Z").fillet(fillet_radius)

# Hinge slot cut through plate on left side
assembly = (
    assembly.faces(">Z").workplane()
    .center(-bracket_length / 2, 0)
    .rect(hinge_slot_length, hinge_slot_width)
    .cutBlind(-bracket_thickness)
)

# Counterbored set screw hole in boss
assembly = (
    assembly.faces(">Z").workplane()
    .center(bracket_length / 2 - boss_length / 2 + boss_length / 2, 0)  # center of boss
    .hole(set_screw_counterbore_diameter, depth=set_screw_counterbore_depth)
    .hole(set_screw_diameter, depth=set_screw_depth)
)

# Reinforcing ribs on interior side of base plate
rib_spacing = (bracket_length - 2 * edge_margin - rib_width) / (rib_count - 1)
rib_positions = [(-bracket_length / 2 + edge_margin + i * rib_spacing, 0) for i in range(rib_count)]

assembly = (
    assembly.faces("<Z").workplane()
    .pushPoints(rib_positions)
    .rect(rib_width, rib_thickness)
    .extrude(rib_height)
)

# Chamfer top outer edges
result = assembly.edges(">Z").chamfer(chamfer_distance)

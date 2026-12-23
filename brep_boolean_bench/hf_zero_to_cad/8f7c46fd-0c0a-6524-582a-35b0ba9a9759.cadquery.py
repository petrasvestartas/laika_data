import cadquery as cq

leaf_length = 70
leaf_width = 30
leaf_thickness = 5
shell_thickness = 1
external_thickness = leaf_thickness + 2 * shell_thickness
tab_length = 20
tab_width = leaf_width
knuckle_radius = 8
knuckle_depth = 6
retainer_radius = 4
retainer_offset = leaf_length / 2 - 10
boss_height = leaf_thickness / 2
hole_diameter = 4
hole_spacing = 12
hole_rows = 2
hole_cols = 4
chamfer_dist = 0.5

# Base external shape
base_rect = (
    cq.Workplane("XY")
    .rect(leaf_length, leaf_width)
    .extrude(external_thickness)
)
# Tab reinforcement
tab = (
    cq.Workplane("XY")
    .rect(tab_length, tab_width)
    .translate((leaf_length / 2 - tab_length / 2, 0, 0))
    .extrude(external_thickness)
)
external = base_rect.union(tab)
# Hollow shell
shell = external.shell(shell_thickness)
# Knuckle cavity cut from inner face
shell = (
    shell.faces("<Z")
    .workplane()
    .center(0, 0)
    .circle(knuckle_radius)
    .cutBlind(knuckle_depth)
)
# Retainer boss on outer face
shell = (
    shell.faces(">Z")
    .workplane()
    .center(retainer_offset, 0)
    .circle(retainer_radius)
    .extrude(boss_height)
)
# Through hole array
shell = (
    shell.faces(">Z")
    .workplane()
    .rarray(hole_spacing, hole_spacing, hole_cols, hole_rows)
    .circle(hole_diameter / 2)
    .cutBlind(external_thickness + 2)
)
# Chamfer outer edges
result = shell.edges("|Z").chamfer(chamfer_dist)

import cadquery as cq

# Parameters
outer_width = 80.0
outer_length = 60.0
outer_height = 30.0
wall_thickness = 2.0
rib_thickness = 1.0
rib_height = 10.0
rib_spacing = 15.0
boss_diameter = 12.0
boss_height = 6.0
boss_hole_diameter = 4.0
chamfer_distance = 0.5

# Base outer box with outer chamfer
outer = cq.Workplane("XY").box(outer_width, outer_length, outer_height)
outer = outer.edges("|Z").chamfer(chamfer_distance)
# Inner void
inner = cq.Workplane("XY").box(
    outer_width - 2 * wall_thickness,
    outer_length - 2 * wall_thickness,
    outer_height - 2 * wall_thickness,
)
result = outer.cut(inner)

# Interior ribs on top interior face (normal -Z)
rib_count_x = int((outer_width - 2 * wall_thickness) // rib_spacing)
rib_depth = outer_length - 2 * wall_thickness
ribs = (
    result.faces("<Z")
    .workplane()
    .rarray(rib_spacing, 0, rib_count_x, 1, center=True)
    .rect(rib_thickness, rib_depth)
    .extrude(rib_height)
)
result = result.union(ribs)

# Mounting boss on +X side with a through hole
boss = (
    result.faces(">X")
    .workplane()
    .circle(boss_diameter / 2)
    .extrude(boss_height)
    .hole(boss_hole_diameter)
)
result = result.union(boss)

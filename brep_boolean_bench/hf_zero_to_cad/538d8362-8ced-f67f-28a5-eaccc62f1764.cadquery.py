import cadquery as cq

# Parameters
base_length = 80.0
base_width = 50.0
base_height = 15.0
corner_radius = 5.0
wall_thickness = 3.0
cradle_radius = 12.0
cradle_depth = 8.0
pocket_length = 40.0
pocket_width = 30.0
pocket_depth = 10.0
lip_height = 2.0
chamfer_distance = 1.0

# Base plate
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Cradle: subtract horizontally oriented cylinder
cyl = (
    cq.Workplane("XY")
    .center(base_length/2 - cradle_radius, base_height/2)
    .circle(cradle_radius)
    .extrude(cradle_depth)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
base_with_cradle = base.cut(cyl)

# Recessed pocket on top centre
pocket = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(pocket_length, pocket_width)
    .extrude(-pocket_depth)
)
base_with_pocket = base_with_cradle.cut(pocket)

# Lip: outer rim with chamfer
outer_length = base_length + 2 * wall_thickness
outer_width = base_width + 2 * wall_thickness
outer = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(lip_height)
)
outer_chamfered = outer.edges("|Z").chamfer(chamfer_distance)
inner = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(lip_height)
)
lip = outer_chamfered.cut(inner)

# Assemble lip with base
assembled = base_with_pocket.union(lip)

result = assembled

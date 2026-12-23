import cadquery as cq

# Parameters
cover_length = 80.0
cover_width = 50.0
cover_thickness = 10.0
corner_radius = 5.0
notch_width = 15.0
notch_depth = 5.0
boss_diameter = 12.0
boss_height = 8.0
boss_hole_diameter = 5.0
boss_offset_x = 30.0
boss_offset_y = 20.0
split_gap = 2.0
split_depth = cover_thickness / 2.0
bolt_hole_diameter = 6.0
chamfer_distance = 1.0
fillet_radius = 5.0

# Base plate with filleted corners
base_plate = (
    cq.Workplane("XY")
    .rect(cover_length, cover_width)
    .extrude(cover_thickness)
)
base_plate = base_plate.edges("|Z").fillet(fillet_radius)

# Side notch cut from right face
notch = (
    cq.Workplane("YZ")
    .center(cover_length / 2, 0)
    .rect(notch_depth, notch_width)
    .extrude(cover_thickness)
)
part = base_plate.cut(notch)

# Mounting bosses on top surface
boss_positions = [
    (boss_offset_x, boss_offset_y),
    (-boss_offset_x, boss_offset_y),
    (boss_offset_x, -boss_offset_y),
    (-boss_offset_x, -boss_offset_y),
]

bosses = cq.Workplane("XY")
for x, y in boss_positions:
    boss = (
        cq.Workplane("XY")
        .center(x, y)
        .circle(boss_diameter / 2)
        .extrude(boss_height)
    )
    bosses = bosses.union(boss)
part = part.union(bosses)

# Through holes in bosses
for x, y in boss_positions:
    part = (
        part
        .faces(">Z")
        .workplane()
        .center(x, y)
        .hole(boss_hole_diameter, depth=boss_height)
    )

# Half-depth split pocket on left side for bolt alignment
split_pocket = (
    cq.Workplane("YZ")
    .center(-cover_length / 2, 0)
    .rect(split_gap, cover_width)
    .extrude(split_depth)
)
part = part.cut(split_pocket)

# Through bolt hole aligned with split pocket (cutting cylinder along X axis)
bolt_cutter = (
    cq.Workplane("YZ")
    .center(-cover_length / 2, 0)
    .circle(bolt_hole_diameter / 2)
    .extrude(cover_length)
)
part = part.cut(bolt_cutter)

# Apply chamfer to outer vertical edges
result = part.edges("|Z").chamfer(chamfer_distance)

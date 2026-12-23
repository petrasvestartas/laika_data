import cadquery as cq

bracket_length = 80.0
bracket_width = 50.0
bracket_thickness = 8.0
outer_fillet_radius = 2.0
boss_radius = 12.0
boss_height = 12.0
hole_diameter = 6.0
hole_offset_x = 20.0
hole_offset_y = 0.0
mount_hole_diameter = 4.0
mount_hole_offset = 10.0
rib_width = 6.0
rib_thickness = 4.0
rib_spacing = 25.0
rib_count = 2
pocket_width = 20.0
pocket_length = 30.0
pocket_depth = 3.0
slot_width = 8.0
slot_length = 25.0
slot_depth = 4.0

base = (
    cq.Workplane("XY")
    .rect(bracket_length, bracket_width)
    .extrude(bracket_thickness)
)
base = base.edges().fillet(outer_fillet_radius)

assembly = (
    base
    .faces(">X")
    .workplane()
    .center(0, 0)
    .circle(boss_radius)
    .extrude(boss_height)
)

assembly = (
    assembly
    .faces(">Z")
    .workplane()
    .center(hole_offset_x, hole_offset_y)
    .hole(hole_diameter)
)

mount_pts = [
    (mount_hole_offset, mount_hole_offset),
    (bracket_length - mount_hole_offset, mount_hole_offset),
    (mount_hole_offset, bracket_width - mount_hole_offset),
    (bracket_length - mount_hole_offset, bracket_width - mount_hole_offset),
]
assembly = (
    assembly
    .faces(">Z")
    .workplane()
    .pushPoints(mount_pts)
    .cskHole(mount_hole_diameter, 82, bracket_thickness)
)

for i in range(rib_count):
    x_offset = -bracket_length/2 + rib_spacing + i * rib_spacing * 2
    rib = (
        cq.Workplane("XY")
        .center(x_offset, 0)
        .rect(rib_width, bracket_width - 2 * mount_hole_offset)
        .extrude(rib_thickness)
    )
    assembly = assembly.union(rib)

assembly = (
    assembly
    .faces(">Y")
    .workplane()
    .center(0, 0)
    .rect(pocket_width, pocket_length)
    .cutBlind(-pocket_depth)
)

assembly = (
    assembly
    .faces(">Y")
    .workplane()
    .center(0, 0)
    .rect(slot_width, slot_length)
    .cutBlind(-slot_depth)
)

result = assembly
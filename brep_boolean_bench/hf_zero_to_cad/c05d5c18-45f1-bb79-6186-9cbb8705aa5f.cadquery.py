import cadquery as cq

block_length = 80.0
block_width = 60.0
block_thickness = 12.0
boss_diameter = 30.0
boss_height = 20.0
blind_hole_diameter = 10.0
blind_hole_depth = 15.0
mount_hole_diameter = 6.0
mount_hole_spacing = 30.0
rib_thickness = 8.0
rib_height = 10.0
chamfer_size = 1.0
fillet_radius = 2.0

base = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_thickness)
)

boss = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
    .translate((0, 0, block_thickness - boss_height / 2))
)

assembly = base.union(boss)

assembly = (
    assembly
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .hole(blind_hole_diameter, blind_hole_depth)
)

mount_points = [
    (-mount_hole_spacing / 2, -block_width / 2 + 10),
    (mount_hole_spacing / 2, -block_width / 2 + 10),
    (-mount_hole_spacing / 2, block_width / 2 - 10),
    (mount_hole_spacing / 2, block_width / 2 - 10),
]

assembly = assembly.workplane().pushPoints(mount_points).hole(mount_hole_diameter)

rib = (
    cq.Workplane("XY")
    .polyline([
        (-block_length / 2, -rib_thickness / 2),
        (-block_length / 2 + rib_height, -rib_thickness / 2),
        (-block_length / 2 + rib_height, rib_thickness / 2),
        (-block_length / 2, rib_thickness / 2),
    ])
    .close()
    .extrude(rib_thickness)
    .translate((0, 0, block_thickness / 2 - rib_thickness / 2))
)

assembly = assembly.union(rib)

result = (
    assembly
    .edges("<<Z")
    .chamfer(chamfer_size)
    .faces("<Z")
    .fillet(fillet_radius)
)

import cadquery as cq

main_length = 100
main_diameter = 30
branch_length = 50
branch_diameter = 24
branch_chamfer = 2
rib_length = 60
rib_height = 6
rib_thickness = 2
rib_fillet = 0.5
boss_length = 8
boss_diameter = 10

main = cq.Workplane("XY").circle(main_diameter / 2).extrude(main_length)
branch = (
    cq.Workplane("YZ", origin=(0, 0, main_length / 2))
    .circle(branch_diameter / 2)
    .extrude(branch_length)
)
tee = main.union(branch)
tee = (
    tee.faces(">X")
        .edges()
        .chamfer(branch_chamfer)
)
rib_offset_y = main_diameter / 2 - rib_height / 2
rib = (
    cq.Workplane("XY")
    .box(rib_thickness, rib_height, rib_length)
    .translate((0, rib_offset_y, main_length / 2))
    .edges()
    .fillet(rib_fillet)
)
rib_mirror = rib.mirror(mirrorPlane="XZ")
result = tee.union(rib).union(rib_mirror)
boss = (
    cq.Workplane("XY")
    .circle(boss_diameter / 2)
    .extrude(boss_length)
    .translate((0, 0, main_length / 2 - boss_length / 2))
)
result = result.union(boss)

import cadquery as cq

outer_length = 80.0
outer_width = 50.0
outer_height = 30.0
wall_thickness = 2.0
boss_diameter = 8.0
boss_height = 12.0
screw_hole_diameter = 4.0
chamfer_distance = 1.0
mount_hole_diameter = 2.0
mount_hole_spacing_x = 20.0
mount_hole_spacing_y = 15.0
mount_rows = 2
mount_cols = 3
connector_cut_width = 20.0
connector_cut_height = 10.0
connector_cut_depth = 5.0

half_len = outer_length / 2
half_wid = outer_width / 2
cut = 10.0

base = (
    cq.Workplane("XY")
    .polyline([
        (-half_len, -half_wid),
        (half_len, -half_wid),
        (half_len, half_wid - cut),
        (half_len - cut, half_wid),
        (-half_len, half_wid),
        (-half_len, -half_wid)
    ])
    .close()
    .extrude(outer_height)
)

shell = base.shell(-wall_thickness)

shell = shell.faces("<X").edges().chamfer(chamfer_distance)

boss = (
    shell.faces("<X").workplane()
    .center(0, 0)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
)

boss = boss.faces("<Z").workplane().hole(screw_hole_diameter)

assembly = shell.union(boss)

assembly = (
    assembly.faces(">X")
    .workplane()
    .center(0, 0)
    .rect(connector_cut_width, connector_cut_height)
    .cutBlind(-connector_cut_depth)
)

assembly = (
    assembly.faces(">Z")
    .workplane()
    .rarray(mount_hole_spacing_x, mount_hole_spacing_y, mount_cols, mount_rows)
    .hole(mount_hole_diameter)
)

result = assembly
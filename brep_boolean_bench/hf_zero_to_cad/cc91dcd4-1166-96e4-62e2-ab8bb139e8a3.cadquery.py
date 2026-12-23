import cadquery as cq

outer_radius_start = 30.0
outer_radius_end = 35.0
inner_radius_base = 15.0
inner_radius_top = 12.0
step_height = 12.0
total_height = 20.0
chamfer_size = 2.0
center_hole_diameter = 8.0
mount_hole_diameter = 4.0
pocket_width = 8.0
pocket_depth = 4.0
relief_cut_width = 2.0
relief_cut_depth = 2.0
keyway_width = 4.0
keyway_length = 20.0
keyway_depth = 5.0
boss_radius = 2.5
boss_height = 6.0

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(inner_radius_base, 0)
    .lineTo(inner_radius_base, step_height)
    .lineTo(inner_radius_top, step_height)
    .lineTo(outer_radius_start, step_height)
    .lineTo(outer_radius_end, total_height)
    .lineTo(0, total_height)
    .close()
)

result = profile.revolve()

result = result.cut(
    cq.Workplane("XY")
    .circle(center_hole_diameter / 2)
    .extrude(total_height + 5)
)

mount_radius = (inner_radius_top + outer_radius_end) / 2
result = (
    result.faces(">Z")
    .workplane()
    .polarArray(radius=mount_radius, startAngle=0, angle=360, count=4)
    .hole(mount_hole_diameter)
)

# top face pocket for screw head recess
result = (
    result.faces(">Z")
    .workplane()
    .center(outer_radius_end / 2, 0)
    .rect(pocket_width, pocket_depth)
    .cutBlind(pocket_depth)
)

result = (
    result.workplane(offset=total_height)
    .center(inner_radius_base / 2, 0)
    .rect(relief_cut_width, relief_cut_depth)
    .cutBlind(relief_cut_depth)
)

result = (
    result.workplane(offset=total_height)
    .center(0, 0)
    .rect(keyway_width, keyway_length)
    .cutBlind(keyway_depth)
)

boss = (
    cq.Workplane("XZ")
    .moveTo(inner_radius_top, step_height)
    .circle(boss_radius)
    .extrude(boss_height)
)
result = result.union(boss)

result = result.faces(">Z").edges().chamfer(chamfer_size)

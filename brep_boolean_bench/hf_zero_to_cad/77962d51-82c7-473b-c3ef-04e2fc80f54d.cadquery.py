import cadquery as cq

outer_radius = 30
block_height = 60
shaft_radius = 8
shoulder_radius = 12
shoulder_height = 15
drill_hole_radius = 4
base_chamfer = 2
boss_radius = 10
boss_height = 8
rib_width = 4
rib_depth = 10
rib_thickness = 3
rib_offset = 0
rib_count = 4

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, block_height)
    .lineTo(0, block_height)
    .close()
)

joint = profile.revolve()

shaft_bore = (
    cq.Workplane("XZ")
    .center(0, 0)
    .circle(shaft_radius)
    .extrude(block_height - shoulder_height)
)
joint = joint.cut(shaft_bore)

shoulder_bore = (
    cq.Workplane("XZ")
    .center(0, 0)
    .circle(shoulder_radius)
    .extrude(shoulder_height)
)
joint = joint.cut(shoulder_bore)

drill_hole = (
    cq.Workplane("XZ")
    .center(0, 0)
    .circle(drill_hole_radius)
    .extrude(block_height + 10)
)
joint = joint.cut(drill_hole)

joint = joint.faces("<Z").edges().chamfer(base_chamfer)

boss = (
    cq.Workplane("XZ")
    .center(0, block_height)
    .circle(boss_radius)
    .extrude(boss_height)
)
joint = joint.union(boss)

joint = (
    joint.faces(">Z").workplane()
    .polarArray(radius=outer_radius, count=rib_count, angle=360, startAngle=0)
    .rect(rib_width, rib_thickness)
    .cutBlind(-rib_depth)
)

result = joint
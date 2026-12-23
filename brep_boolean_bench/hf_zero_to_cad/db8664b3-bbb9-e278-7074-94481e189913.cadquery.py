import cadquery as cq
leaf_length = 80
leaf_width = 30
leaf_thickness = 5
flange_extension = 12
fillet_radius = 2
chamfer_distance = 0.8
boss_diameter = 12
boss_height = 8
counterbore_diameter = 8
counterbore_depth = 4
through_hole_diameter = 4
rib_thickness = 2
rib_height = 2
rib_spacing = 10

base = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (leaf_length, 0),
        (leaf_length, leaf_width),
        (leaf_length, leaf_width + flange_extension),
        (0, leaf_width + flange_extension),
        (0, 0),
    ])
    .close()
    .extrude(leaf_thickness)
    .edges("|Z")
    .fillet(fillet_radius)
)

center_x = leaf_length / 2
center_y = leaf_width / 2

boss = (
    base.faces(">Z")
    .workplane()
    .center(center_x, center_y)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
)

counterbore = (
    boss.faces(">Z")
    .workplane()
    .center(0, 0)
    .circle(counterbore_diameter / 2)
    .cutBlind(counterbore_depth)
)

through_hole = (
    counterbore.faces(">Z")
    .workplane()
    .center(0, 0)
    .hole(through_hole_diameter)
)

rib_positions = []
pos = rib_spacing / 2
while pos < leaf_length - rib_spacing / 2:
    rib_positions.append(pos)
    pos += rib_spacing

combined = through_hole
for x in rib_positions:
    rib = (
        combined.faces("<Z")
        .workplane()
        .pushPoints([(x - leaf_length / 2, -flange_extension / 2)])
        .rect(rib_thickness, leaf_thickness)
        .extrude(-rib_height)
    )
    combined = combined.union(rib)

result = combined.edges().chamfer(chamfer_distance)

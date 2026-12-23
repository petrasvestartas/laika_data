import cadquery as cq

main_length = 80.0
branch_length = 40.0
main_radius = 12.0
branch_radius = 9.0
wall_thickness = 2.0
chamfer_distance = 4.0
rib_height = 3.0
rib_width = 5.0
rib_count = 6
hole_diameter = 6.0

main_outer = (
    cq.Workplane("XY")
    .circle(main_radius)
    .extrude(main_length)
)
main_inner = (
    cq.Workplane("XY")
    .circle(main_radius - wall_thickness)
    .extrude(main_length)
)
branch_outer = (
    cq.Workplane("YZ")
    .circle(branch_radius)
    .extrude(branch_length)
    .translate((0, 0, main_length / 2))
)
branch_outer = branch_outer.faces(">X").edges().chamfer(chamfer_distance)
branch_inner = (
    cq.Workplane("YZ")
    .circle(branch_radius - wall_thickness)
    .extrude(branch_length)
    .translate((0, 0, main_length / 2))
)
outer_union = main_outer.union(branch_outer)
inner_union = main_inner.union(branch_inner)
tee = outer_union.cut(inner_union)

ribs = cq.Workplane("XY")
for i in range(rib_count):
    angle = i * 360.0 / rib_count
    rib = (
        cq.Workplane("XY")
        .box(rib_width, rib_height, main_length)
        .translate((main_radius - rib_width / 2, 0, main_length / 2))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    ribs = ribs.union(rib)
tee = tee.union(ribs)

hole = (
    cq.Workplane("YZ")
    .circle(hole_diameter / 2)
    .extrude(branch_length + 2)
    .translate((0, 0, main_length / 2))
)
result = tee.cut(hole)

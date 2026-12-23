import cadquery as cq

outer_diameter = 30.0
wall_thickness = 3.0
outer_radius = outer_diameter / 2.0
inner_radius = outer_radius - wall_thickness

main_length = 80.0
branch_length = 60.0
fillet_radius = 2.0
chamfer_dist = 0.5

boss_diameter = 12.0
boss_height = 5.0
counterbore_dia = 8.0
counterbore_depth = 2.0

mount_hole_dia = 5.0

rib_width = 10.0
rib_height = 5.0
rib_depth = 3.0

# Main pipe solid
main_pipe = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(main_length)
)

# Branch pipe solid, intersecting at middle of main pipe
branch_pipe = (
    cq.Workplane("YZ")
    .circle(outer_radius)
    .extrude(branch_length)
    .translate((0, 0, main_length / 2.0))
)

# Union with fillet around the intersection
tee = main_pipe.union(branch_pipe).edges().fillet(fillet_radius)

# Inner cavity for hollow tee
inner_main = (
    cq.Workplane("XY")
    .circle(inner_radius)
    .extrude(main_length)
)
inner_branch = (
    cq.Workplane("YZ")
    .circle(inner_radius)
    .extrude(branch_length)
    .translate((0, 0, main_length / 2.0))
)
inner_cavity = inner_main.union(inner_branch)

# Recessed boss on branch
boss = (
    cq.Workplane("YZ")
    .circle(boss_diameter / 2.0)
    .extrude(boss_height)
    .translate((branch_length / 2.0, 0, main_length / 2.0))
)

# Counterbore cut from boss
counterbore = (
    cq.Workplane("YZ")
    .circle(counterbore_dia / 2.0)
    .extrude(counterbore_depth)
    .translate((branch_length / 2.0, 0, main_length / 2.0 + boss_height))
)

# Mounting holes on main pipe wall
hole_positions = [
    ( outer_radius - wall_thickness / 2.0, main_length / 4.0 ),
    (-(outer_radius - wall_thickness / 2.0), 3 * main_length / 4.0 )
]
hole_cylinders = []
for x_center, z_center in hole_positions:
    hole = (
        cq.Workplane("YZ")
        .circle(mount_hole_dia / 2.0)
        .extrude(wall_thickness + 2.0)
        .translate((x_center, 0, z_center))
    )
    hole_cylinders.append(hole)

# External rib for stiffness with chamfer on its edges
rib = (
    cq.Workplane("XZ")
    .rect(rib_width, rib_height)
    .extrude(rib_depth)
    .translate((0, outer_radius + rib_depth / 2.0, main_length / 2.0))
    .edges()
    .chamfer(chamfer_dist)
)

# Assemble full part
result = tee.union(boss).cut(inner_cavity).cut(counterbore)
for hc in hole_cylinders:
    result = result.cut(hc)
result = result.union(rib)

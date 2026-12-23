import cadquery as cq

# Parameters
main_pipe_outer_d = 30
pipe_wall = 4
main_pipe_inner_d = main_pipe_outer_d - 2 * pipe_wall
main_pipe_length = 80
branch_length = 40
hole_diameter = 8
hole_spacing = 20
edge_chamfer = 1.0
fillet_radius = 2.0
flange_extra_r = 5
flange_thickness = 4

# Derived dimensions
main_outer_r = main_pipe_outer_d / 2.0
main_inner_r = main_pipe_inner_d / 2.0
branch_outer_r = main_outer_r
branch_inner_r = main_inner_r
flange_outer_r = branch_outer_r + flange_extra_r
flange_inner_r = branch_outer_r

# Main pipe cylinder
main_cyl = (
    cq.Workplane("XY")
    .circle(main_outer_r)
    .extrude(main_pipe_length)
)
# Cut inner
main_pipe = main_cyl.cut(
    cq.Workplane("XY")
    .circle(main_inner_r)
    .extrude(main_pipe_length)
)
# Branch pipe cylinder (along X)
branch_cyl = (
    cq.Workplane("YZ")
    .circle(branch_outer_r)
    .extrude(branch_length)
)
branch_pipe = branch_cyl.cut(
    cq.Workplane("YZ")
    .circle(branch_inner_r)
    .extrude(branch_length)
)
# Position branch so its midpoint aligns with main pipe centre
branch_pipe = branch_pipe.translate((-branch_length / 2.0, 0, main_pipe_length / 2.0))
# Union tee
tee = main_pipe.union(branch_pipe)
# Add flange on branch outlet (+X side)
flange = (
    cq.Workplane("YZ")
    .center(branch_length / 2.0, main_pipe_length / 2.0)
    .circle(flange_outer_r)
    .circle(flange_inner_r)
    .extrude(flange_thickness)
)
tee = tee.union(flange)
# Add fillet on external cylindrical edges (excluding branch interior)
tee = tee.edges("|Z").fillet(fillet_radius)
# Chamfer on branch exterior edges (including flange)
tee = tee.edges("(>X) or (<X)").chamfer(edge_chamfer)
# Add three threaded holes on branch flange (+X face)
holes = [
    (0, -hole_spacing),
    (0, 0),
    (0, hole_spacing)
]
tee = (
    tee.faces(">X")
    .workplane()
    .pushPoints(holes)
    .hole(hole_diameter)
)
result = tee
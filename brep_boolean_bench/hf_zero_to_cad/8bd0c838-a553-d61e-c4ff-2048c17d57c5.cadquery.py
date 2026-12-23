import cadquery as cq

# Parameters
main_pipe_outer_dia = 40.0
main_pipe_wall_thickness = 3.0
branch_pipe_outer_dia = 30.0
branch_pipe_wall_thickness = 2.5
tee_length = 80.0
branch_length = 50.0
boss_dia = 12.0
boss_height = 8.0
through_hole_dia = 6.0
through_hole_offset = 20.0
mounting_hole_dia = 5.0
mounting_hole_spacing = 25.0
rib_width = 10.0
rib_thickness = 2.0
rib_length = 40.0

# Derived dimensions
main_outer_radius = main_pipe_outer_dia / 2.0
main_inner_radius = main_outer_radius - main_pipe_wall_thickness
branch_outer_radius = branch_pipe_outer_dia / 2.0
branch_inner_radius = branch_outer_radius - branch_pipe_wall_thickness
boss_radius = boss_dia / 2.0
through_hole_radius = through_hole_dia / 2.0

# Main pipe outer cylinder (X axis)
main_outer = (
    cq.Workplane("XY")
    .circle(main_outer_radius)
    .extrude(tee_length)
)

# Branch pipe outer cylinder (Y axis)
branch_outer = (
    cq.Workplane("YZ")
    .circle(branch_outer_radius)
    .extrude(branch_length)
)

# Union of outer volumes
tee_outer = main_outer.union(branch_outer)

# Main pipe inner cut
main_inner = (
    cq.Workplane("XY")
    .circle(main_inner_radius)
    .extrude(tee_length)
)

# Branch pipe inner cut
branch_inner = (
    cq.Workplane("YZ")
    .circle(branch_inner_radius)
    .extrude(branch_length)
)

# Hollow tee by subtracting inner volumes
tee_hollow = tee_outer.cut(main_inner).cut(branch_inner)

# Boss on branch interior (radial cylinder, flush with inner wall)
boss = (
    cq.Workplane("YZ")
    .circle(boss_radius)
    .extrude(boss_height)
    .translate((branch_inner_radius - boss_height / 2.0, 0, 0))
)

tee_with_boss = tee_hollow.union(boss)

# Through hole on main run (perpendicular to X axis)
through_hole = (
    cq.Workplane("YZ")
    .center(through_hole_offset, 0)
    .circle(through_hole_radius)
    .extrude(main_outer_radius * 2)
)

tee_with_hole = tee_with_boss.cut(through_hole)

# Mounting holes on left end of main pipe (X = -tee_length/2)
mount_face = tee_with_hole.faces("<X")
tee_with_mounts = (
    mount_face.workplane()
    .pushPoints([(-mounting_hole_spacing / 2, 0), (mounting_hole_spacing / 2, 0)])
    .hole(mounting_hole_dia)
)

# Reinforcement rib inside main pipe, oriented along X axis
rib = (
    cq.Workplane("YZ")
    .rect(rib_width, rib_thickness)
    .extrude(rib_length)
    .translate((-rib_length / 2, 0, 0))
)

result = tee_with_mounts.union(rib)

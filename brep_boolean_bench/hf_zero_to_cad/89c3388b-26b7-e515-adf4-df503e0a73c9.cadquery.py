import cadquery as cq

# Parameters
main_pipe_length = 80.0
branch_pipe_length = 40.0
main_pipe_diameter = 30.0
branch_pipe_diameter = 25.0
wall_thickness = 4.0
boss_diameter = 20.0
boss_height = 12.0
sensor_hole_diameter = 8.0
mount_hole_diameter = 5.0
mount_hole_spacing = 30.0
fillet_radius_small = 0.5

# Main pipe outer cylinder (X axis)
main_outer = (
    cq.Workplane("XY")
    .cylinder(main_pipe_length, main_pipe_diameter / 2)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
# Branch pipe outer cylinder (Y axis)
branch_outer = (
    cq.Workplane("XY")
    .cylinder(branch_pipe_length, branch_pipe_diameter / 2)
    .rotate((0, 0, 0), (1, 0, 0), -90)
)
tee_outer = main_outer.union(branch_outer)
# Inner cylinders for hollow sections
main_inner = (
    cq.Workplane("XY")
    .cylinder(main_pipe_length, (main_pipe_diameter / 2) - wall_thickness)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
branch_inner = (
    cq.Workplane("XY")
    .cylinder(branch_pipe_length, (branch_pipe_diameter / 2) - wall_thickness)
    .rotate((0, 0, 0), (1, 0, 0), -90)
)
tee_hollow = tee_outer.cut(main_inner).cut(branch_inner)
# Raised boss on the end of the branch (aligned with Y)
boss = (
    cq.Workplane("XY")
    .cylinder(boss_height, boss_diameter / 2)
    .rotate((0, 0, 0), (1, 0, 0), -90)
    .translate((0, branch_pipe_length / 2 + boss_height / 2, 0))
)
tee_with_boss = tee_hollow.union(boss)
# Sensor through-hole through branch and boss
sensor_hole = (
    cq.Workplane("XY")
    .cylinder(branch_pipe_length + boss_height, sensor_hole_diameter / 2)
    .rotate((0, 0, 0), (1, 0, 0), -90)
)
result = tee_with_boss.cut(sensor_hole)
# Mounting holes on boss far face (+Y)
result = (
    result.faces(">Y")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)])
    .hole(mount_hole_diameter)
)
# Small fillet on the outer edge of the boss (+Y face)
result = result.faces(">Y").edges().fillet(fillet_radius_small)

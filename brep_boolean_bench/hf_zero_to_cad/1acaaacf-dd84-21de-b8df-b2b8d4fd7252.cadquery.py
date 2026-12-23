import cadquery as cq

# Parameters
main_diameter = 40.0
branch_diameter = 30.0
wall_thickness = 4.0
main_length = 80.0
branch_length = 60.0
branch_hole_diameter = 10.0
base_thickness = 6.0
fillet_radius = 1.0

main_outer_radius = main_diameter / 2.0
branch_outer_radius = branch_diameter / 2.0
main_inner_radius = main_outer_radius - wall_thickness
branch_inner_radius = branch_outer_radius - wall_thickness

# Base plate: composite sketch (rectangle + two circles + small rectangle protrusion) extruded
base = (
    cq.Workplane('XY')
    .sketch()
    .rect(main_length, branch_length / 2.0)
    .push([(-main_length / 4.0, 0)])
    .circle(main_outer_radius)
    .push([(main_length / 4.0, 0)])
    .circle(branch_outer_radius)
    .push([(0, -branch_length / 4.0)])
    .rect(15.0, 8.0)
    .finalize()
    .extrude(base_thickness)
)

# Main outer cylinder (aligned along X)
main_outer = (
    cq.Workplane('XY')
    .cylinder(main_length, main_outer_radius)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
# Main inner cylinder (hollow)
main_inner = (
    cq.Workplane('XY')
    .cylinder(main_length, main_inner_radius)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
# Branch outer cylinder (aligned along Z)
branch_outer = cq.Workplane('XY').cylinder(branch_length, branch_outer_radius)
# Branch inner cylinder (hollow)
branch_inner = cq.Workplane('XY').cylinder(branch_length, branch_inner_radius)

# Combine outer shape and subtract hollows
tee_outer = main_outer.union(branch_outer)
tee_hollowed = tee_outer.cut(main_inner).cut(branch_inner)
# Fuse with base plate
assembly = tee_hollowed.union(base)
# Through-hole on branch (aligned with Z)
branch_hole = cq.Workplane('XY').cylinder(branch_length, branch_hole_diameter / 2.0)
result = assembly.cut(branch_hole)
# Small fillet on edges near origin (intersection region) to break sharp edges
result = result.edges().filter(lambda e: e.Center().Length < wall_thickness * 2).fillet(fillet_radius)

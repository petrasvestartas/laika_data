import cadquery as cq

# Parameters
sphere_radius = 30.0
shell_thickness = 2.0
inlet_radius = 8.0
inlet_chamfer = 2.0
boss_diameter = 10.0
boss_length = 20.0
boss_intersection = 1.0

# Outer spherical profile (quarter circle)
outer_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0, sphere_radius)
    .threePointArc((sphere_radius, sphere_radius), (sphere_radius, 0))
    .lineTo(0, 0)
    .close()
)
outer_solid = outer_profile.revolve(360)
# Inlet cutter (side cylinder)
inlet_cutter = (
    cq.Workplane("YZ")
    .center(sphere_radius, 0)
    .circle(inlet_radius)
    .extrude(2 * sphere_radius)
)
outer_with_inlet = outer_solid.cut(inlet_cutter)
# Chamfer inlet edges
outer_chamfered = outer_with_inlet.edges().chamfer(inlet_chamfer, inlet_chamfer)
# Inner spherical profile for hollowing
inner_r = sphere_radius - shell_thickness
inner_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0, inner_r)
    .threePointArc((inner_r, inner_r), (inner_r, 0))
    .lineTo(0, 0)
    .close()
)
inner_solid = inner_profile.revolve(360)
# Create thin shell by subtracting inner solid
shell_body = outer_chamfered.cut(inner_solid)
# Boss solid (cylinder) intersecting the outer surface
boss_solid = (
    cq.Workplane("XY")
    .cylinder(boss_length + boss_intersection, boss_diameter / 2)
    .translate((0, 0, sphere_radius - boss_intersection))
)
# Union shell and boss into a single solid
result = shell_body.union(boss_solid)
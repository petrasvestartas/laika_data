import cadquery as cq

# Parameters
housing_outer_radius = 30
housing_length = 80
wall_thickness = 3
bearing_radius = 10
bearing_width = 12
retainer_depth = 5
clearance = 0.5
chamfer_size = 1.0
entry_diameter = 16
entry_center_z = 20
pocket_center_z = 40

# Base cylindrical housing
housing = cq.Workplane('XY').circle(housing_outer_radius).extrude(housing_length)
# Uniform wall thickness
housing = housing.shell(-wall_thickness)
# Bearing retainer pocket (rectangular cut into side wall)
pocket_block = (
    cq.Workplane('YZ')
    .center(0, pocket_center_z)
    .rect(2 * bearing_radius + clearance, bearing_width)
    .extrude(retainer_depth)
    .translate((housing_outer_radius - wall_thickness - retainer_depth, 0, 0))
)
housing = housing.cut(pocket_block)
# Entry hole through side wall
entry_cyl = (
    cq.Workplane('YZ')
    .center(0, entry_center_z)
    .circle(entry_diameter / 2)
    .extrude(wall_thickness * 2)
    .translate((housing_outer_radius - wall_thickness - wall_thickness, 0, 0))
)
housing = housing.cut(entry_cyl)
# Chamfer edges around entry hole for safety (filter by Z position)
housing = housing.edges().filter(lambda e: abs(e.Center().z - entry_center_z) < 0.5).chamfer(chamfer_size)
result = housing
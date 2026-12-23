import cadquery as cq

outer_diameter = 60.0
body_length = 70.0
flange_thickness = 8.0
flange_diameter = 80.0
wall_thickness = 2.0
base_radius = 5.0
boss_diameter = 20.0
boss_height = 12.0
lattice_cell_size = 10.0
lattice_thickness = 2.0
fillet_radius = 2.0

outer_radius = outer_diameter / 2.0
flange_radius = flange_diameter / 2.0
half_body = body_length / 2.0

profile = (
    cq.Workplane("XZ")
    .moveTo(base_radius, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, half_body)
    .threePointArc((outer_radius, half_body + fillet_radius), (flange_radius, half_body + flange_thickness))
    .lineTo(base_radius, half_body + flange_thickness)
    .close()
)

full_solid = profile.revolve(360)

shell = full_solid.shell(-wall_thickness)

inner_cavity = (
    cq.Workplane("XY")
    .circle(outer_radius - wall_thickness)
    .extrude(body_length)
)

num_x = int((outer_diameter - 2 * wall_thickness) // lattice_cell_size) + 1
num_y = num_x
z_rods = cq.Workplane("XY")
for i in range(num_x):
    for j in range(num_y):
        x = - (outer_diameter - 2 * wall_thickness) / 2.0 + i * lattice_cell_size
        y = - (outer_diameter - 2 * wall_thickness) / 2.0 + j * lattice_cell_size
        if (x**2 + y**2) <= ((outer_diameter - 2 * wall_thickness) / 2.0) ** 2:
            rod = (
                cq.Workplane("XY")
                .center(x, y)
                .circle(lattice_thickness / 2.0)
                .extrude(body_length)
            )
            z_rods = z_rods.union(rod)

num_y2 = num_x
num_z = num_x
x_rods = cq.Workplane("YZ")
for i in range(num_y2):
    for j in range(num_z):
        y = - (outer_diameter - 2 * wall_thickness) / 2.0 + i * lattice_cell_size
        z = - (outer_diameter - 2 * wall_thickness) / 2.0 + j * lattice_cell_size
        if (y**2 + z**2) <= ((outer_diameter - 2 * wall_thickness) / 2.0) ** 2:
            rod = (
                cq.Workplane("YZ")
                .center(y, z)
                .circle(lattice_thickness / 2.0)
                .extrude(outer_diameter - 2 * wall_thickness)
            )
            x_rods = x_rods.union(rod)

y_rods = cq.Workplane("XZ")
for i in range(num_x):
    for j in range(num_z):
        x = - (outer_diameter - 2 * wall_thickness) / 2.0 + i * lattice_cell_size
        z = - (outer_diameter - 2 * wall_thickness) / 2.0 + j * lattice_cell_size
        if (x**2 + z**2) <= ((outer_diameter - 2 * wall_thickness) / 2.0) ** 2:
            rod = (
                cq.Workplane("XZ")
                .center(x, z)
                .circle(lattice_thickness / 2.0)
                .extrude(outer_diameter - 2 * wall_thickness)
            )
            y_rods = y_rods.union(rod)

lattice = (z_rods.union(x_rods).union(y_rods)).intersect(inner_cavity)

boss = (
    cq.Workplane("XY")
    .circle(boss_diameter / 2.0)
    .extrude(boss_height)
    .translate((0, 0, half_body + flange_thickness + boss_height / 2.0))
)

result = shell.union(lattice).union(boss)

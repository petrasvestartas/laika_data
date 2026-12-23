import cadquery as cq
import numpy as np

# Parameters
outer_diameter = 80.0
cover_thickness = 6.0
rim_thickness = 4.0
rim_fillet = 1.5
boss_diameter = 15.0
boss_height = 10.0
lattice_cell_size = 8.0
lattice_bar_thickness = 1.5
mount_hole_diameter = 3.0
mount_hole_offset = 20.0

# Derived dimensions
outer_radius = outer_diameter / 2.0
inner_radius = outer_radius - rim_thickness
boss_radius = boss_diameter / 2.0

# Base outer shell created by revolving a rectangular profile
profile = (
    cq.Workplane("XZ")
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, cover_thickness)
    .lineTo(inner_radius, cover_thickness)
    .lineTo(inner_radius, 0)
    .close()
)
outer_shell = profile.revolve().edges().fillet(rim_fillet)

# Central mounting boss (protruding upward from top surface)
central_boss = (
    cq.Workplane("XY")
    .workplane(offset=cover_thickness)
    .circle(boss_radius)
    .extrude(boss_height)
)

# Interior cylindrical bounding volume for lattice
interior_cylinder = (
    cq.Workplane("XY")
    .circle(inner_radius)
    .extrude(cover_thickness)
)

# Generate lattice bars in X direction
lattice = cq.Workplane("XY")
num_x = int(np.ceil((2 * inner_radius) / lattice_cell_size)) + 1
for i in range(num_x):
    x_pos = -inner_radius + i * lattice_cell_size
    bar = (
        cq.Workplane("XY")
        .center(x_pos, 0)
        .rect(lattice_bar_thickness, 2 * inner_radius * 2)
        .extrude(cover_thickness)
    )
    lattice = lattice.union(bar)
# Generate lattice bars in Y direction
num_y = num_x
for i in range(num_y):
    y_pos = -inner_radius + i * lattice_cell_size
    bar = (
        cq.Workplane("XY")
        .center(0, y_pos)
        .rect(2 * inner_radius * 2, lattice_bar_thickness)
        .extrude(cover_thickness)
    )
    lattice = lattice.union(bar)
# Trim lattice to interior cylinder
lattice = lattice.intersect(interior_cylinder)

# Mounting holes on rim (four cardinal directions)
mounting_holes = (
    outer_shell
    .faces("+Z")
    .workplane()
    .pushPoints([
        (mount_hole_offset, 0),
        (-mount_hole_offset, 0),
        (0, mount_hole_offset),
        (0, -mount_hole_offset),
    ])
    .hole(mount_hole_diameter)
)

# Combine all features
result = (
    mounting_holes
    .union(central_boss)
    .union(lattice)
)

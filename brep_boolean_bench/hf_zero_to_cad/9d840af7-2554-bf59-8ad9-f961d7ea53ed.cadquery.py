import cadquery as cq

# Parameters (max 100 units)
base_width = 80.0
base_depth = 60.0
base_height = 12.0
wall_thickness = 4.0
socket_width = 30.0
socket_depth = 20.0
socket_height = 8.0
socket_taper = 2.0
fillet_radius = 2.0
lattice_spacing = 8.0
lattice_diameter = 3.0

cyl_height = base_height - 2 * wall_thickness
count_x = int((base_width - 2 * wall_thickness) // lattice_spacing)
count_y = int((base_depth - 2 * wall_thickness) // lattice_spacing)
union_lattice = None
for ix in range(count_x):
    for iy in range(count_y):
        x = (ix - (count_x - 1) / 2) * lattice_spacing
        y = (iy - (count_y - 1) / 2) * lattice_spacing
        cyl = (
            cq.Workplane('XY')
            .center(x, y)
            .circle(lattice_diameter / 2)
            .extrude(cyl_height)
        )
        solid = cyl.val()
        if union_lattice is None:
            union_lattice = solid
        else:
            union_lattice = union_lattice.fuse(solid)

outer_block = (
    cq.Workplane('XY')
    .box(base_width, base_depth, base_height, centered=True)
    .faces('>Z')
    .fillet(fillet_radius)
)

inner_box = (
    cq.Workplane('XY')
    .box(base_width - 2 * wall_thickness, base_depth - 2 * wall_thickness, base_height - wall_thickness, centered=True)
    .translate((0, 0, wall_thickness/2))
)

hollowed = outer_block.cut(inner_box)

socket_body = (
    cq.Workplane('XY')
    .box(socket_width, socket_depth, socket_height, centered=True)
    .translate((0, 0, -0.5 * base_height + wall_thickness + socket_height/2))
    .edges('<Z and >Y')
    .chamfer(socket_taper)
)

with_socket = hollowed.cut(socket_body)

result = with_socket.cut(union_lattice)

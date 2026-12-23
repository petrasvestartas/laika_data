import cadquery as cq

enclosure_length = 80.0
enclosure_width = 60.0
enclosure_height = 40.0
wall_thickness = 3.0
lid_thickness = 4.0
interior_fillet_radius = 2.0
hinge_pin_radius = 2.0
hinge_pin_length = enclosure_width - 2 * wall_thickness
hinge_plate_thickness = 3.0

outer_box = cq.Workplane("XY").box(enclosure_length, enclosure_width, enclosure_height)
# Create shell with open top (+Z face removed)
base_shell = outer_box.faces("+Z").shell(-wall_thickness)
# Fillet interior vertical edges
base_shell = base_shell.edges("|Z").fillet(interior_fillet_radius)

# Lid (separate piece)
lid = cq.Workplane("XY").box(
    enclosure_length - 2 * wall_thickness,
    enclosure_width - 2 * wall_thickness,
    lid_thickness,
)
# Position lid on top of the enclosure
lid = lid.translate((0, 0, (enclosure_height - lid_thickness) / 2))

# Hinge block attached to right side wall
hinge_block = cq.Workplane("XY").box(
    hinge_plate_thickness,
    enclosure_width - 2 * wall_thickness,
    enclosure_height - lid_thickness,
)
hinge_block = hinge_block.translate(
    (
        enclosure_length / 2 - wall_thickness - hinge_plate_thickness / 2,
        0,
        0,
    )
)

# Hinge pin running along Y direction, passing through block and lid
hinge_pin = (
    cq.Workplane("XY")
    .cylinder(hinge_pin_length, hinge_pin_radius)
    .rotate((0, 0, 0), (1, 0, 0), 90)
)
pin_x = enclosure_length / 2 - wall_thickness - hinge_plate_thickness / 2
hinge_pin = hinge_pin.translate((pin_x, 0, 0))

# Assemble all components
result = base_shell.union(lid).union(hinge_block).union(hinge_pin)

import cadquery as cq

# Parameters
outer_diameter = 80.0
outer_radius = outer_diameter / 2.0
flange_width = 6.0
flange_outer_radius = outer_radius + flange_width
flange_thickness = 3.0
base_height = 10.0
total_height = base_height + flange_thickness
central_pad_diameter = 40.0
central_pad_radius = central_pad_diameter / 2.0
recess_depth = 2.0
mounting_hole_diameter = 5.0
mounting_hole_offset = 15.0
chamfer_size = 1.0

# Axisymmetric stepped profile revolved to create base with flanged rim
part = (
    cq.Workplane("XZ")
    .moveTo(flange_outer_radius, 0)
    .vLineTo(total_height)
    .hLineTo(outer_radius)
    .vLineTo(base_height)
    .hLineTo(0)
    .close()
    .revolve()
)

# Chamfer outer top edge for safety
part = part.faces(">Z").edges().chamfer(chamfer_size)

# Recessed mounting pad pocket on top surface within inner region
part = (
    part.faces(">Z")
    .workplane()
    .circle(central_pad_radius)
    .cutBlind(-recess_depth)
)

# Mounting holes through the part, positioned on recessed pad area
hole_positions = [
    (mounting_hole_offset, 0),
    (-mounting_hole_offset, 0),
    (0, mounting_hole_offset),
    (0, -mounting_hole_offset),
]
part = (
    part.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(mounting_hole_diameter)
)

result = part

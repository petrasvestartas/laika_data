import cadquery as cq

# Parametric dimensions (units, max 100)
outer_flange_radius = 40.0
ring2_outer_radius = 28.0
ring2_inner_radius = 22.0
ring1_outer_radius = 18.0
ring1_inner_radius = 12.0
bore_radius = 8.0
chamfer_size = 2.0
set_screw_radius = 2.5
set_screw_offset = outer_flange_radius - 5.0
ring1_height = 6.0
spacer_height = 2.0
ring2_height = 6.0
flange_height = 10.0

# Derived total length along the axis (X direction)
total_length = ring1_height + spacer_height + ring2_height + flange_height

# Profile sketch in XZ plane (axis = X)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, ring1_inner_radius)
    .lineTo(ring1_height, ring1_inner_radius)
    .lineTo(ring1_height, ring1_outer_radius)
    .lineTo(ring1_height + spacer_height, ring1_outer_radius)
    .lineTo(ring1_height + spacer_height, ring2_inner_radius)
    .lineTo(ring1_height + spacer_height + ring2_height, ring2_inner_radius)
    .lineTo(ring1_height + spacer_height + ring2_height, ring2_outer_radius)
    .lineTo(total_length, ring2_outer_radius)
    .lineTo(total_length, outer_flange_radius)
    .lineTo(total_length, 0)
    .close()
)

# Revolve profile about X axis to create axisymmetric collar
collar = profile.revolve()

# Central bore through the entire length (aligned with X axis)
central_bore = cq.Workplane("YZ").cylinder(total_length + 2, bore_radius)
collar = collar.cut(central_bore)

# Set screw counterbore on outer flange (cylinder aligned with X axis)
set_screw = (
    cq.Workplane("YZ")
    .center(0, set_screw_offset)
    .cylinder(total_length + 2, set_screw_radius)
)
collar = collar.cut(set_screw)

# Internal pocket on the inner side of the first ring (for weight reduction)
inner_face = collar.faces("<X").workplane()
# pocket parameters
pocket_radius = ring1_inner_radius - 2.0
pocket_depth = 3.0
collar = inner_face.circle(pocket_radius).cutBlind(-pocket_depth)

# Chamfer outermost edge of the outer flange
collar = collar.faces(">X").edges().chamfer(chamfer_size)

result = collar
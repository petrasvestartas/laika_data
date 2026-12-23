import cadquery as cq

# Parameters
outer_size = 70.0
tube_length = 100.0
wall_thickness = 2.0
notch_width = 20.0
notch_depth = 10.0
hole_diameter = 5.0
hole_spacing_x = 25.0
hole_spacing_z = 35.0
chamfer_size = 1.0
rib_thickness = 2.0
rib_width = 10.0
rib_height = 5.0

half = outer_size / 2.0
notch_start_x = half - notch_width
notch_top_y = half
notch_bottom_y = half - notch_depth

# Base profile with notch
base_profile = (
    cq.Workplane("XY")
    .moveTo(-half, -half)
    .lineTo(half, -half)
    .lineTo(half, notch_bottom_y)
    .lineTo(notch_start_x, notch_bottom_y)
    .lineTo(notch_start_x, notch_top_y)
    .lineTo(-half, notch_top_y)
    .close()
)

# Extrude and create thin wall
solid = base_profile.extrude(tube_length)
thin_walled = solid.shell(-wall_thickness)

# Chamfer longitudinal edges
chamfered = thin_walled.edges("|Z").chamfer(chamfer_size)

# Screw holes on +Y outer face
hole_pattern = (
    chamfered
    .faces(">Y")
    .workplane()
    .rarray(hole_spacing_x, hole_spacing_z, 3, 2, center=True)
    .hole(hole_diameter)
)

# Single central reinforcement rib on -Y inner face, extruded outward
rib = (
    hole_pattern
    .faces("<Y")
    .workplane()
    .rect(rib_width, rib_thickness)
    .extrude(-rib_height)
)

# Union rib with main body
result = hole_pattern.union(rib)

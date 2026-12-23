import cadquery as cq

# Parameters
shield_length = 80.0
shield_width = 60.0
segment_height = 10.0
max_height = 70.0
twist_step = 12.0  # degrees per segment
growth_factor = 0.95
base_thickness = 4.0
vent_diameter = 5.0
vent_rows = 4
vent_cols = 5
vent_spacing_x = 12.0
vent_spacing_y = 12.0
chamfer_size = 1.0

# Initial dimensions
current_length = shield_length
current_width = shield_width
current_angle = 0.0
current_z = 0.0

# Start with base rectangle extruded to give initial thickness
result = (
    cq.Workplane("XY")
    .rect(current_width, current_length)
    .extrude(base_thickness)
)

# Lofted underbody shield creation
while current_z < max_height - segment_height:
    next_length = current_length * growth_factor
    next_width = current_width * growth_factor
    next_angle = current_angle + twist_step
    # Loft from current top face to next profile with twist and reduced size
    result = (
        result
        .faces(">Z")
        .workplane()
        .rect(current_width, current_length)
        .workplane(offset=segment_height)
        .transformed(rotate=(0, 0, next_angle))
        .rect(next_width, next_length)
        .loft(combine=True)
    )
    # Update for next iteration
    current_length = next_length
    current_width = next_width
    current_angle = next_angle
    current_z += segment_height

# Add vent pattern on the top surface
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .rarray(vent_spacing_x, vent_spacing_y, vent_cols, vent_rows)
    .hole(vent_diameter)
)

# Apply chamfer to vertical edges for safety
result = result.edges("|Z").chamfer(chamfer_size)

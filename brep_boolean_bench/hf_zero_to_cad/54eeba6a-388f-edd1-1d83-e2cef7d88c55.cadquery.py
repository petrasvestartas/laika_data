import cadquery as cq
import math

# Parameters
max_dimension = 100.0

diffuser_length = 80.0
inlet_radius = 20.0
outlet_radius = 40.0
flange_length = 10.0
flange_thickness = 5.0
wall_thickness = 2.5
fillet_radius = 1.5
mount_hole_dia = 5.0
mount_hole_radius = 25.0
mount_hole_count = 4

# Derived radii for outer shape before shell
outer_flange_radius = inlet_radius + flange_thickness
outer_outlet_radius = outlet_radius + wall_thickness
total_length = flange_length + diffuser_length

# Build outer solid by revolving a composite profile
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(outer_flange_radius, 0)
    .lineTo(outer_flange_radius, flange_length)
    .lineTo(outer_outlet_radius, total_length)
    .lineTo(0, total_length)
    .close()
)
outer_solid = profile.revolve()

# Shell to create thin wall
hollow = outer_solid.shell(-wall_thickness)

# Open outlet by cutting the top cap
opened = (
    hollow
    .faces(">Z")
    .workplane()
    .circle(outlet_radius - wall_thickness/2)
    .cutBlind(-(wall_thickness + 0.5))
)

# Apply fillet at the rim of the outlet
filleted = opened.edges(">Z").fillet(fillet_radius)

# Add mounting holes on the flange (bottom face)
points = [
    (
        mount_hole_radius * math.cos(i * 2 * math.pi / mount_hole_count),
        mount_hole_radius * math.sin(i * 2 * math.pi / mount_hole_count)
    )
    for i in range(mount_hole_count)
]
result = (
    filleted
    .faces("<Z")
    .workplane()
    .pushPoints(points)
    .hole(mount_hole_dia)
)

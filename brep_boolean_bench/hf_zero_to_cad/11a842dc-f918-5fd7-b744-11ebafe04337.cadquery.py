import cadquery as cq
import math

# Parameters
flange_outer_radius = 40.0
flange_thickness = 5.0
through_hole_diameter = 10.0
conical_extension_length = 30.0
conical_angle_deg = 20.0
chamfer_distance = 2.0
mount_hole_diameter = 5.0
mount_hole_count = 4

# Derived dimensions
through_hole_radius = through_hole_diameter / 2.0
conical_angle_rad = math.radians(conical_angle_deg)
conical_radius_increment = conical_extension_length * math.tan(conical_angle_rad)
conical_outer_radius = flange_outer_radius + conical_radius_increment
mount_hole_radius = (flange_outer_radius + conical_outer_radius) / 2.0

# Revolve profile using polyline on XZ plane
result = (
    cq.Workplane('XZ')
    .polyline([
        (through_hole_radius, 0),
        (flange_outer_radius, 0),
        (flange_outer_radius, flange_thickness),
        (conical_outer_radius, flange_thickness + conical_extension_length),
        (through_hole_radius, flange_thickness + conical_extension_length),
    ])
    .close()
    .revolve()
)

# Chamfer outer rim on top face
result = result.faces(">Z").edges().chamfer(chamfer_distance)

# Countersink central through‑hole from top face
result = (
    result.faces(">Z")
    .workplane()
    .cskHole(through_hole_diameter * 1.2, 8.0, 82)
)

# Add mounting holes on top flange face
result = (
    result.faces(">Z")
    .workplane()
    .polarArray(radius=mount_hole_radius, startAngle=0, angle=360, count=mount_hole_count)
    .hole(mount_hole_diameter)
)

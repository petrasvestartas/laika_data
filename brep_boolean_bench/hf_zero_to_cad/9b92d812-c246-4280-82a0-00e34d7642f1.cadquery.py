import cadquery as cq
import math

# Gear parameters
number_of_teeth = 18
module = 5.0
pressure_angle_deg = 20.0
gear_thickness = 15.0
lead_angle_deg = 8.0

# Derived dimensions
pitch_diameter = module * number_of_teeth
pitch_radius = pitch_diameter / 2.0
addendum = module
dedendum = 1.25 * module
outer_radius = pitch_radius + addendum
root_radius = pitch_radius - dedendum
hub_radius = pitch_radius * 0.2
hub_height = gear_thickness

# Keyway dimensions
key_width = 2.0
key_depth = gear_thickness * 0.6
key_length = hub_radius * 2.0

# Chamfer size
chamfer_distance = 0.5

# Helper to generate gear profile radius based on angle

def radius_at_angle(theta):
    # Determine position within a tooth
    tooth_angle = 2.0 * math.pi / number_of_teeth
    tooth_width_angle = tooth_angle * 0.6  # 60% of pitch allocated to tooth
    # Normalize angle to [0, tooth_angle)
    local = theta % tooth_angle
    if local < tooth_width_angle:
        return outer_radius
    else:
        return root_radius

# Parametric curve for gear outline

def gear_point(t):
    theta = t * 2.0 * math.pi  # t in [0,1]
    r = radius_at_angle(theta)
    return (r * math.cos(theta), r * math.sin(theta))

# Build helical gear body using twistExtrude
gear_body = (
    cq.Workplane("XY")
    .parametricCurve(lambda t: gear_point(t))
    .twistExtrude(gear_thickness, lead_angle_deg)
)

# Hub cylinder
hub = (
    cq.Workplane("XY")
    .circle(hub_radius)
    .extrude(hub_height)
)

# Combine gear and hub
combined = gear_body.union(hub)

# Keyway cut (rectangular slot through hub)
keyway = (
    cq.Workplane("XY")
    .box(key_length, key_width, key_depth)
    .translate((0, 0, gear_thickness / 2.0 - key_depth / 2.0))
)

# Apply keyway cut
result = combined.cut(keyway)

# Add chamfer to outer gear edges for safety
result = result.edges(">Z").chamfer(chamfer_distance)

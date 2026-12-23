import cadquery as cq
import math
# Parameters
gear_outer_radius = 45.0
gear_tooth_amplitude = 5.0
gear_width = 15.0
herringbone_twist = 30.0
num_teeth = 12
bore_diameter = 10.0
keyway_width = 4.0
keyway_depth = 6.0
chamfer_size = 0.5
# Derived values
gear_root_radius = gear_outer_radius - gear_tooth_amplitude
pitch_angle = 2 * math.pi / num_teeth
tooth_width = (2 * math.pi * gear_root_radius) / num_teeth * 0.6
# Base cylinder (gear blank)
base_blank = cq.Workplane('XY').circle(gear_root_radius).extrude(gear_width)
# Function to create a helical tooth half
def create_tooth_half(twist_angle):
    tooth = (
        cq.Workplane('XY')
        .center(gear_root_radius, 0)
        .rect(tooth_width, gear_tooth_amplitude)
        .twistExtrude(gear_width / 2, twist_angle)
    )
    assembly = base_blank
    for i in range(num_teeth):
        angle = i * 360 / num_teeth
        rotated_tooth = tooth.rotate((0, 0, 0), (0, 0, 1), angle)
        assembly = assembly.union(rotated_tooth)
    return assembly
# Positive and negative halves
half_positive = create_tooth_half(herringbone_twist)
half_negative = create_tooth_half(-herringbone_twist)
# Combine halves (union of solids)
gear_body = half_positive.union(half_negative)
# Central bore
gear_with_bore = gear_body.faces('>Z').workplane().hole(bore_diameter)
# Keyway slot through gear body
keyway = (
    gear_with_bore.workplane(offset=0)
    .center(bore_diameter/2 + keyway_depth/2, 0)
    .rect(keyway_width, gear_width)
    .cutBlind(-gear_width)
)
# Chamfer outer vertical edges
result = (
    keyway.edges('|Z')
    .chamfer(chamfer_size)
)

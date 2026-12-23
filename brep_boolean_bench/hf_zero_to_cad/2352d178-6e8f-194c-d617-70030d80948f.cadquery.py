import cadquery as cq

# Parameters
base_width = 40.0
base_thickness = 8.0
arm_length = 70.0
arm_width = 30.0
arm_height = 12.0
taper_angle = -5.0
chamfer_distance = 1.5
hole_diameter = 4.0
hole_spacing = 12.0
rib_height = 4.0
rib_width = 20.0
slot_width = 6.0
slot_depth = 4.0

# Base plate
result = (
    cq.Workplane('XY')
    .rect(base_width, base_width)
    .extrude(base_thickness)
)

# Arm extrusion with taper
result = (
    result.faces('>Z')
    .workplane()
    .rect(arm_width, arm_height)
    .extrude(arm_length, taper=taper_angle)
)

# Chamfer tip of tapered arm
result = (
    result.faces('>Z')
    .edges()
    .chamfer(chamfer_distance)
)

# Mounting holes pattern on base (four corners)
hole_positions = [
    (-base_width/2 + hole_spacing, -base_width/2 + hole_spacing),
    ( base_width/2 - hole_spacing, -base_width/2 + hole_spacing),
    ( base_width/2 - hole_spacing,  base_width/2 - hole_spacing),
    (-base_width/2 + hole_spacing,  base_width/2 - hole_spacing)
]
result = (
    result.faces('<Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

# Reinforcing rib on underside of base (centered)
result = (
    result.faces('<Z')
    .workplane()
    .rect(rib_width, rib_width)
    .extrude(rib_height)
)

# Clearance slot along arm length for pivot pin (cut through arm)
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(slot_width, slot_depth)
    .cutBlind(-slot_depth)
)

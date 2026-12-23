import cadquery as cq

# Parameters
plate_length = 80.0
plate_width = 60.0
plate_thickness = 8.0
chamfer_distance = 2.0
cavity_length = 40.0
cavity_width = 30.0
cavity_depth = 6.0
hole_diameter = 5.0
hole_offset = 10.0
rib_height = 2.0
rib_width = 8.0
boss_radius = 6.0
boss_height = 4.0
fillet_radius = 0.5

# Base plate
result = (
    cq.Workplane("XY")
    .box(plate_length, plate_width, plate_thickness, centered=True)
    .edges("|Z")
    .chamfer(chamfer_distance)
)

# Central clearance cavity (cut from top)
result = (
    result
    .faces(">Z")
    .workplane()
    .rect(cavity_length, cavity_width)
    .cutBlind(-cavity_depth)
)

# Fillet interior edges of cavity for safety
result = (
    result
    .faces("<Z")
    .edges()
    .fillet(fillet_radius)
)

# Mounting holes at four corners
hole_positions = [
    ( plate_length/2 - hole_offset,  plate_width/2 - hole_offset),
    (-plate_length/2 + hole_offset,  plate_width/2 - hole_offset),
    (-plate_length/2 + hole_offset, -plate_width/2 + hole_offset),
    ( plate_length/2 - hole_offset, -plate_width/2 + hole_offset)
]
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

# Two perpendicular ribs on top surface crossing the centre
# Rib 1 (along X direction)
result = (
    result
    .faces(">Z")
    .workplane()
    .rect(plate_length - 2*hole_offset, rib_width)
    .extrude(rib_height)
)
# Rib 2 (along Y direction)
result = (
    result
    .faces(">Z")
    .workplane()
    .rect(rib_width, plate_width - 2*hole_offset)
    .extrude(rib_height)
)

# Add cylindrical boss on one short edge for alignment
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, -plate_width/2 + boss_radius + 2)
    .circle(boss_radius)
    .extrude(boss_height)
)

# Fillet top edges of ribs for safety
result = (
    result
    .faces(">Z")
    .edges()
    .fillet(fillet_radius)
)

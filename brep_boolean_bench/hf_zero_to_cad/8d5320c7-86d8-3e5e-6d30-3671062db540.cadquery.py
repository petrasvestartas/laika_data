import cadquery as cq

plate_length = 80.0
plate_width = 50.0
plate_thickness = 8.0
boss_outer_diameter = 50.0
boss_inner_diameter = 30.0
boss_height = 30.0
chamfer_distance = 2.0
hole_diameter = 6.0
hole_pattern_radius = boss_outer_diameter/2 - chamfer_distance - hole_diameter/2

# Base plate
result = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

# Add cylindrical boss on top of plate, centered
result = (
    result
    .faces('>Z')
    .workplane()
    .circle(boss_outer_diameter/2)
    .extrude(boss_height)
)

# Create inner bearing bore (through-hole) in boss
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(boss_inner_diameter)
)

# Add a rectangular retention slot across inner bore (functional feature)
slot_width = boss_inner_diameter * 0.6
slot_height = boss_inner_diameter * 0.15
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(slot_width, slot_height)
    .cutBlind(-boss_height/2)
)

# Chamfer top perimeter edge of boss for safety
result = (
    result
    .faces('>Z')
    .edges()
    .chamfer(chamfer_distance)
)

# Create six through-holes around boss circumference at mid-height
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(0, 0, boss_height/2))
    .polarArray(radius=hole_pattern_radius, count=6, startAngle=0, angle=360)
    .hole(hole_diameter)
)

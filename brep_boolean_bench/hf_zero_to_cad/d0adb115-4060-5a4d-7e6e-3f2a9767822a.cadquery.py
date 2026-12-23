import cadquery as cq

leg_length_short = 50.0
leg_length_long = 80.0
leg_thickness = 8.0
extrude_depth = 8.0
keyway_width = 6.0
keyway_depth = 4.0
keyway_length = 30.0
through_hole_diameter = 5.0
through_hole_offset = 20.0
chamfer_size = 1.0

# Create L profile points
L_profile = [
    (0, 0),
    (leg_length_long, 0),
    (leg_length_long, leg_thickness),
    (leg_thickness, leg_thickness),
    (leg_thickness, leg_length_short),
    (0, leg_length_short),
]

result = cq.Workplane('XY').polyline(L_profile).close().extrude(extrude_depth)

# Apply chamfer to outer edges
result = result.edges().chamfer(chamfer_size)

# Keyway recessed on short leg (face with normal +Y)
short_leg_face = result.faces('>Y')
result = short_leg_face.workplane(centerOption='CenterOfMass')\
    .center(leg_thickness/2, leg_length_short/2 - keyway_length/2)\
    .rect(keyway_width, keyway_length)\
    .cutBlind(-keyway_depth)

# Through hole on long leg (face with normal +X)
long_leg_face = result.faces('>X')
result = long_leg_face.workplane(centerOption='CenterOfMass')\
    .center(leg_length_long/2, extrude_depth/2)\
    .moveTo(through_hole_offset, extrude_depth/2)\
    .circle(through_hole_diameter/2)\
    .cutBlind(-extrude_depth)

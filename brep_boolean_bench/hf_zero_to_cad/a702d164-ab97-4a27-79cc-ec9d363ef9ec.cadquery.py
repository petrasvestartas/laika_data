import cadquery as cq

bracket_width = 80.0
bracket_height = 50.0
bracket_thickness = 8.0
fillet_radius = 2.0
chamfer_distance = 1.0
reinforcement_radius = 30.0
reinforcement_center_offset = 10.0
mount_hole_dia = 5.0
mount_hole_spacing = 60.0
counterbore_dia = 8.0
counterbore_depth = 5.0
blind_hole_dia = 4.0
blind_hole_depth = 10.0
slot_width = 6.0
slot_length = 20.0

# Base plate with fillet and chamfer
part = (
    cq.Workplane('XY')
    .rect(bracket_width, bracket_height, centered=False)
    .extrude(bracket_thickness)
    .edges('|Z and >X')
    .fillet(fillet_radius)
    .edges('>Y')
    .chamfer(chamfer_distance)
)

# Mounting holes on top face (two holes)
part = (
    part.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(-mount_hole_spacing/2, bracket_height/2 - 5), (mount_hole_spacing/2, bracket_height/2 - 5)])
    .hole(mount_hole_dia)
)

# Blind counterbore on inner face (centered)
part = (
    part.faces('<Z')
    .workplane(centerOption='CenterOfMass')
    .hole(blind_hole_dia, depth=blind_hole_depth)
    .hole(counterbore_dia, depth=counterbore_depth)
)

# Slot on the side face for cable routing
part = (
    part.faces('>Y')
    .workplane(centerOption='CenterOfBoundBox')
    .rect(slot_length, slot_width)
    .cutBlind(-bracket_thickness/2)
)

# Curved reinforcement rib on the outer side (+Y)
reinforcement = (
    cq.Workplane('XY')
    .center(reinforcement_center_offset, bracket_height/2 + reinforcement_radius)
    .circle(reinforcement_radius)
    .extrude(bracket_thickness)
    .translate((0, 0, 0))
)

result = part.union(reinforcement)

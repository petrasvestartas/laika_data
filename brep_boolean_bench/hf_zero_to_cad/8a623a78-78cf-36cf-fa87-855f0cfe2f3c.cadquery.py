import cadquery as cq

# Parameters
block_length = 80.0
block_width = 40.0
block_thickness = 15.0
bearing_dia = 30.0
bearing_offset = 10.0  # distance from front face to bearing center
set_screw_dia = 5.0
set_screw_pocket_w = 12.0
set_screw_pocket_h = 8.0
set_screw_pocket_depth = 6.0
chamfer_size = 2.0
mount_hole_dia = 4.0
mount_hole_spacing = 30.0
rib_thickness = 4.0
rib_height = 6.0

# Base block
result = (cq.Workplane('XY')
    .rect(block_length, block_width)
    .extrude(block_thickness)
)

# Bearing bore (through)
result = (result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(-block_length/2 + bearing_offset, 0)
    .hole(bearing_dia)
)

# Set screw pocket on side face (+X)
result = (result
    .faces('>X')
    .workplane(centerOption='CenterOfMass')
    .rect(set_screw_pocket_w, set_screw_pocket_h)
    .cutBlind(set_screw_pocket_depth)
    .center(0, 0)
    .hole(set_screw_dia)
)

# Chamfered rectangular opening on top face
opening_w = 20.0
opening_h = 12.0
result = (result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, block_width/4)
    .rect(opening_w, opening_h)
    .cutBlind(block_thickness/2)
    .edges('|Z')
    .chamfer(chamfer_size)
)

# Mounting bolt holes pattern on bottom face
result = (result
    .faces('<Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([(-mount_hole_spacing/2, -block_width/4), (mount_hole_spacing/2, -block_width/4)])
    .hole(mount_hole_dia)
)

# Add ribs on interior side walls for stiffness
rib_profile = (cq.Workplane('YZ')
    .rect(rib_thickness, rib_height)
    .extrude(block_length - 2*set_screw_pocket_depth))
result = result.union(rib_profile.translate((0, 0, block_thickness/2)))

# Add fillet to edges where block meets bearing bore for safety
result = result.edges("(>Z and <X)").fillet(0.5)

# Add counterbore for set screw (countersunk)
result = (result
    .faces('>X')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .cskHole(set_screw_dia, 2.0, 5.0)
)

import cadquery as cq

# Parameters
base_width = 80.0
base_depth = 30.0
base_thickness = 5.0
base_corner_radius = 2.0
blind_hole_diameter = 6.0
blind_hole_depth = 4.0
v_groove_width = 20.0
v_groove_depth = 3.0
side_pocket_width = 10.0
side_pocket_depth = 4.0
chamfer_distance = 0.8

# Base plate with filleted corners
result = (
    cq.Workplane("XY")
    .rect(base_width, base_depth)
    .extrude(base_thickness)
    .edges("|Z")
    .fillet(base_corner_radius)
)

# Blind hole centered on top face
result = (
    result
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .circle(blind_hole_diameter / 2)
    .cutBlind(blind_hole_depth)
)

# V‑groove cut on top surface (triangular cut)
result = (
    result
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .moveTo(-v_groove_width / 2, 0)
    .lineTo(0, -v_groove_depth)
    .lineTo(v_groove_width / 2, 0)
    .close()
    .cutBlind(v_groove_depth)
)

# Side pocket on +X face
result = (
    result
    .faces('>X')
    .workplane()
    .center(0, 0)
    .rect(side_pocket_width, side_pocket_depth)
    .cutBlind(side_pocket_depth)
)

# Chamfer on edges of the side pocket (edges on +X face)
result = (
    result
    .edges('>X')
    .chamfer(chamfer_distance)
)

import cadquery as cq

# Parameters
body_length = 70.0
outer_radius = 12.0
wall_thickness = 3.0
fillet_radius = 2.0
rib_width = 10.0
rib_height = 6.0
rib_depth = 5.0
blind_hole_diameter = 6.0
blind_hole_depth = 8.0
chamfer_size = 0.8

# Base capsule (rectangular block approximating capsule shape)
base = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(body_length, 2 * outer_radius)
    .extrude(wall_thickness)
    .edges("|Z")
    .fillet(fillet_radius)
)

# Rib on the right side
rib = (
    base
    .faces(">X")
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_height)
    .extrude(rib_depth)
)

# Blind hole on the top face
with_hole = (
    rib
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .circle(blind_hole_diameter / 2)
    .cutBlind(blind_hole_depth)
)

# Chamfer on the rib outer edge for safety
result = (
    with_hole
    .edges("((>X) and (<<Z))")
    .chamfer(chamfer_size)
)

import cadquery as cq

# Parameter definitions
overall_diameter = 60.0
cap_thickness = 30.0
recess_diameter = 30.0
recess_depth = 12.0
fillet_radius = 2.0
chamfer_distance = 1.0
mount_hole_diameter = 4.0
mount_hole_offset = 20.0
slot_width = 6.0
slot_height = 12.0
slot_depth = 5.0
rib_thickness = 3.0
rib_width = 10.0
rib_height = 8.0

# Base solid disc
result = (
    cq.Workplane("XY")
    .circle(overall_diameter / 2)
    .extrude(cap_thickness)
)

# Add rectangular slot on side (partial cut through wall)
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(overall_diameter / 2, 0, cap_thickness / 2))
    .rect(slot_width, slot_height)
    .cutBlind(-slot_depth)
)

# Central circular recess on top face
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .circle(recess_diameter / 2)
    .cutBlind(-recess_depth)
)

# Fillet around the recess edge (bottom circular edge of pocket)
result = result.edges("(<<Z)").fillet(fillet_radius)

# Chamfer all edges for safety
result = result.edges().chamfer(chamfer_distance)

# Mounting holes on outer perimeter (through thickness)
mount_pts = [
    (mount_hole_offset, 0),
    (-mount_hole_offset, 0),
    (0, mount_hole_offset),
    (0, -mount_hole_offset),
]
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(mount_pts)
    .hole(mount_hole_diameter)
)

# Internal reinforcement rib protruding from bottom face
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

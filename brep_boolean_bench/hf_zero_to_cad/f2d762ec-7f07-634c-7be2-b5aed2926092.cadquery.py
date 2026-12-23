import cadquery as cq

# Parameters
clamp_length = 70.0
clamp_width = 30.0
clamp_thickness = 8.0
jaw_slot_width = 6.0
jaw_slot_depth = 20.0
rib_height = 4.0
rib_thickness = 3.0
flange_width = 15.0
flange_length = 30.0
flange_thickness = 6.0
tap_hole_diameter = 5.0
bevel_distance = 2.0
chamfer_distance = 1.0

# Base clamp body with central rectangular slot for jaw
base_body = (
    cq.Workplane("XY")
    .box(clamp_length, clamp_width, clamp_thickness, centered=(True, True, False))
    .faces(">Z")
    .workplane()
    .rect(jaw_slot_width, jaw_slot_depth)
    .cutBlind(-clamp_thickness)
)

# Reinforcement rib on top surface (unioned)
rib = (
    base_body
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(rib_thickness, rib_height)
    .extrude(rib_height)
)

# Union body and rib to maintain single solid
body_with_rib = base_body.union(rib)

# Flange on the +X end of the clamp (unioned)
flange = (
    body_with_rib
    .faces(">X")
    .workplane()
    .center(0, 0)
    .rect(flange_length, flange_width)
    .extrude(flange_thickness)
)

# Union flange with previous geometry
full_part = body_with_rib.union(flange)

# Tapped hole centered on the flange top face
with_hole = (
    full_part
    .faces(">Z")
    .workplane()
    .hole(tap_hole_diameter)
)

# Apply 45° bevel (chamfer) on the outer edge of the flange
result = (
    with_hole
    .edges("|Z and >X")
    .chamfer(bevel_distance)
    .edges("|Z and <X")
    .chamfer(chamfer_distance)
)

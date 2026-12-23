import cadquery as cq

# Parameters
arm_length = 80.0
arm_width = 30.0
flange_width = 40.0
flange_height = 20.0
shell_thickness = 2.0
pocket_width = 20.0
pocket_height = 10.0
pocket_depth = 12.0
pilot_hole_dia = 5.0
fillet_radius = 0.5

# Base profile sketch (half cross‑section) on the XZ plane
half_profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(flange_width / 2, 0)
    .lineTo(flange_width / 2, flange_height)
    .lineTo(arm_width / 2, arm_length)
    .lineTo(0, arm_length)
    .close()
)

# Revolve to obtain a solid arm
solid_arm = half_profile.revolve(360)

# Shell to create thin‑walled support arm
shelled = solid_arm.shell(-shell_thickness)

# Internal pocket located midway along the arm length
with_pocket = (
    shelled.faces(">Z").first()
    .workplane()
    .transformed(offset=(0, 0, -arm_length / 2))
    .center(0, 0)
    .rect(pocket_width, pocket_height)
    .cutBlind(-pocket_depth)
)

# Pilot hole through the side flange (drilled radially)
with_hole = (
    with_pocket.faces("<Y").first()
    .workplane()
    .center(flange_width / 4, flange_height / 2)
    .hole(pilot_hole_dia)
)

# Fillet internal intersections (edges created by pocket and hole)
result = with_hole.edges().fillet(fillet_radius)

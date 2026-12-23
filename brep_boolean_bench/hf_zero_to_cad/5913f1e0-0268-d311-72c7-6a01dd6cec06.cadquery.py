import cadquery as cq

# Parameters
arm_length = 80.0
arm_width = 20.0
arm_height = 10.0
wall_thickness = 2.0
rib_width = 3.0
rib_height = 4.0
slot_width = 5.0
slot_depth = wall_thickness
tapped_hole_diameter = 5.0
chamfer_distance = 1.0

# Base rectangular solid
base = (
    cq.Workplane("XY")
    .rect(arm_width, arm_height)
    .extrude(arm_length)
)

# Create hollow core by shelling
hollow = base.shell(-wall_thickness)

# Apply chamfer on the four longitudinal edges of the hollow arm (|Z)
chamfered = hollow.edges("|Z").chamfer(chamfer_distance, chamfer_distance)

# Internal rib for stiffness (centered longitudinally)
rib = (
    cq.Workplane("XY")
    .rect(rib_width, rib_height)
    .extrude(arm_length - 2 * wall_thickness)
)

rib = rib.translate((0, 0, wall_thickness))

# Combine rib with chamfered arm
arm_with_rib = chamfered.union(rib)

# Add side slot for weight reduction (cut into +Y face)
arm_with_slot = (
    arm_with_rib
    .faces(">Y")
    .workplane()
    .center(0, arm_length / 2)
    .rect(slot_width, arm_height - 2 * wall_thickness)
    .cutBlind(-slot_depth)
)

# Add tapped hole on inner side (+X face), positioned quarter length from base
hole_z = arm_length * 0.25
arm_with_hole = (
    arm_with_slot
    .faces(">X")
    .workplane()
    .center(0, hole_z)
    .hole(tapped_hole_diameter, depth=arm_width - 2 * wall_thickness)
)

result = arm_with_hole

import cadquery as cq

# Parameters
block_length = 80.0
block_width = 50.0
base_height = 10.0
boss_diameter = 12.0
boss_extra_height = 5.0
through_hole_diameter = 6.0
mount_hole_diameter = 8.0
mount_hole_offset = 15.0
rib_thickness = 2.0
rib_width = 10.0
rib_spacing = 15.0
chamfer_size = 1.0

# Base plate with central boss outline (same height as base)
base = (
    cq.Workplane("XY")
    .sketch()
    .rect(block_length, block_width)
    .circle(boss_diameter / 2)
    .finalize()
    .extrude(base_height)
)

# Additional boss height
boss = (
    base.faces(">Z")
    .workplane()
    .circle(boss_diameter / 2)
    .extrude(boss_extra_height)
)

joint_block = base.union(boss)

# Through hole through entire part
joint_block = joint_block.faces(">Z").workplane().hole(through_hole_diameter)

# Mounting holes on four side faces
for direction in ["+X", "-X", "+Y", "-Y"]:
    joint_block = (
        joint_block.faces(direction)
        .workplane(centerOption="CenterOfMass")
        .pushPoints([
            (mount_hole_offset, 0),
            (-mount_hole_offset, 0),
        ])
        .hole(mount_hole_diameter)
    )

# Underside ribs for stiffness (created as separate solid and united)
num_ribs = int((block_length - 2 * rib_spacing) / rib_spacing) + 1
rib_positions = [ -block_length/2 + rib_spacing + i * rib_spacing for i in range(num_ribs) ]

ribs = (
    joint_block.faces("<Z")
    .workplane()
    .pushPoints([(x, 0) for x in rib_positions])
    .rect(rib_width, block_width - 2 * rib_spacing)
    .extrude(rib_thickness)
)

joint_block = joint_block.union(ribs)

# Chamfer on the top circular edge of the boss
joint_block = joint_block.faces(">Z").edges("%CIRCLE").chamfer(chamfer_size)

result = joint_block
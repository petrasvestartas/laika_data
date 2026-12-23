import cadquery as cq

# Dimensions
overall_length = 80
overall_width = 40
base_thickness = 14
lever_arm_length = 45
lever_arm_width = 12
lever_arm_thickness = 5
pivot_hole_dia = 4
pin_hole_dia = 6
pin_hole_offset = 20
mount_hole_dia = 5
mount_hole_offset = 10
rib_width = 6
rib_height = 6
chamfer_size = 0.2

# Base plate
base = cq.Workplane("XY").box(overall_length, overall_width, base_thickness, centered=(True, True, False))

# Lever arm extrude from top surface
lever_solid = (
    base.faces(">Z").workplane()
    .moveTo(-lever_arm_length/2, 0)
    .lineTo(lever_arm_length/2, 0)
    .lineTo(lever_arm_length/2, lever_arm_width)
    .threePointArc((0, lever_arm_width + 6), (-lever_arm_length/2, lever_arm_width))
    .close()
    .extrude(lever_arm_thickness)
)

# Combine base and lever
part = base.union(lever_solid)

# Pivot hole through lever arm
pivot_center_x = 0
pivot_center_y = lever_arm_width/2
part = (
    part
    .faces(">Z").workplane(centerOption="CenterOfMass")
    .pushPoints([(pivot_center_x, pivot_center_y)])
    .hole(pivot_hole_dia)
)

# Ejector pin hole in base plate
pin_center_x = -overall_length/2 + pin_hole_offset
pin_center_y = 0
part = (
    part
    .faces("<Z").workplane()
    .pushPoints([(pin_center_x, pin_center_y)])
    .hole(pin_hole_dia)
)

# Mounting holes at four corners
corner_x = overall_length/2 - mount_hole_offset
corner_y = overall_width/2 - mount_hole_offset
part = (
    part
    .faces("<Z").workplane()
    .pushPoints([
        ( corner_x,  corner_y),
        (-corner_x,  corner_y),
        (-corner_x, -corner_y),
        ( corner_x, -corner_y)
    ])
    .hole(mount_hole_dia)
)

# Bottom ribs for added stiffness (cut from bottom)
rib_spacing = overall_width/3
rib_positions = [(-rib_spacing, 0), (rib_spacing, 0)]
for rx, ry in rib_positions:
    part = (
        part
        .faces("<Z").workplane()
        .rect(rib_width, rib_width)
        .translate((rx, ry, 0))
        .cutBlind(-rib_height)
    )

# Apply chamfer to outer faces edges only
result = part.faces(">X or <X or >Y or <Y or >Z or <Z").edges().chamfer(chamfer_size)

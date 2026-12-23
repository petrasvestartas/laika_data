import cadquery as cq

# Parameters
base_length = 60
arm_width = 20
base_thickness = 8
shoulder1_length = 20
shoulder1_width = 30
shoulder1_thickness = 6
shoulder2_length = 15
shoulder2_width = 40
shoulder2_thickness = 5
hole_diameter = 5
mount_hole_diameter = 6
rib_width = 5
rib_height = 3
rib_spacing = 12
chamfer_dist = 1
groove_length = 40
groove_width = 4
groove_depth = base_thickness + 1

# Base lever arm
base = (
    cq.Workplane("XY")
    .rect(base_length, arm_width)
    .extrude(base_thickness)
)

# First shoulder extrusion
shoulder1_center_x = base_length / 2 + shoulder1_length / 2
shoulder1 = (
    base.faces(">Z")
    .workplane()
    .center(shoulder1_center_x, 0)
    .rect(shoulder1_width, shoulder1_length)
    .extrude(shoulder1_thickness)
)

# Second shoulder extrusion
shoulder2_center_x = base_length / 2 + shoulder1_length + shoulder2_length / 2
shoulder2 = (
    base.faces(">Z")
    .workplane()
    .center(shoulder2_center_x, 0)
    .rect(shoulder2_width, shoulder2_length)
    .extrude(shoulder2_thickness)
)

# Combine base and shoulders
result = base.union(shoulder1).union(shoulder2)

# Central through hole (vertical)
result = result.faces(">Z").workplane().hole(hole_diameter)

# Mounting hole on first shoulder (offset in Y)
mount_x = shoulder1_center_x
mount_y = shoulder1_width / 4
result = result.faces(">Z").workplane().center(mount_x, mount_y).hole(mount_hole_diameter)

# Longitudinal groove cut through base (centered)
groove = (
    cq.Workplane("XY")
    .rect(groove_length, groove_width)
    .extrude(groove_depth)
    .translate(cq.Vector(0, 0, base_thickness / 2))
)
result = result.cut(groove)

# Recessed ribs on bottom face (cut pockets)
rib_count = int(base_length // rib_spacing) + 1
result = (
    result.faces("<Z")
    .workplane()
    .rarray(rib_spacing, 0, rib_count, 1)
    .rect(rib_width, arm_width - 2)
    .cutBlind(-rib_height)
)

# Chamfer outer edges of shoulders and base
result = result.edges(">X").chamfer(chamfer_dist)

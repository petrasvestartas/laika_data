import cadquery as cq

# Parameters
jaw_length = 80.0
jaw_height = 30.0
jaw_thickness = 8.0
slot_width = 5.0
slot_length = 60.0
slot_center_spacing = 12.0
fillet_radius = 2.0
chamfer_size = 1.0
mount_hole_dia = 5.0
mount_hole_offset = 10.0
rib_thickness = 3.0
rib_width = 15.0
rib_length = jaw_height - 2 * mount_hole_offset

# Base plate creation
base = (
    cq.Workplane("XY")
    .rect(jaw_length, jaw_height)
    .extrude(jaw_thickness)
)
# Parallel slots cut through thickness
for y_offset in (-slot_center_spacing / 2, slot_center_spacing / 2):
    base = (
        base.faces(">Z")
        .workplane()
        .center(0, y_offset)
        .rect(slot_width, slot_length)
        .cutBlind(-jaw_thickness)
    )
# Mounting holes on top surface near each end
for x_offset in (-jaw_length / 2 + mount_hole_offset, jaw_length / 2 - mount_hole_offset):
    base = (
        base.faces(">Z")
        .workplane()
        .center(x_offset, 0)
        .hole(mount_hole_dia)
    )
# Reinforcement rib on back face (bottom side)
rib = (
    base.faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_length)
    .extrude(rib_thickness)
)
# Combine base and rib into single solid
result = base.union(rib)
# Fillet outer vertical edges for safety
result = (
    result.edges("|Z")
    .fillet(fillet_radius)
)
# Chamfer leading edge (right side of jaw)
result = (
    result.edges(">X")
    .chamfer(chamfer_size)
)

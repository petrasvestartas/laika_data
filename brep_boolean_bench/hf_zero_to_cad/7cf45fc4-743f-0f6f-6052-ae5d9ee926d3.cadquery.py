import cadquery as cq

# Parameters
lever_length = 80.0
lever_width = 20.0
lever_thickness = 10.0
slot_width = 8.0
slot_depth = 6.0
slot_offset_from_tip = 30.0
chamfer_size = 1.0
grip_hole_diameter = 6.0
grip_hole_offset_from_tip = 15.0
mount_hole_diameter = 4.0
mount_hole_spacing = 12.0
mount_hole_setback = 5.0
rib_length = 30.0
rib_width = 4.0
rib_thickness = 2.0

# Base lever profile with side slot using polyline and extrusion
lever = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (lever_length, 0),
        (lever_length, lever_width),
        (lever_length - slot_offset_from_tip, lever_width),
        (lever_length - slot_offset_from_tip, lever_width - slot_depth),
        (lever_length - slot_offset_from_tip - slot_width, lever_width - slot_depth),
        (lever_length - slot_offset_from_tip - slot_width, lever_width),
        (0, lever_width),
        (0, 0)
    ])
    .close()
    .extrude(lever_thickness)
)

# Chamfer the tip (X=0) for ergonomic edge
lever = lever.faces("<X").edges().chamfer(chamfer_size)

# Grip hole near tip for ergonomic grip
lever = (
    lever.faces("<X")
    .workplane()
    .center(grip_hole_offset_from_tip, lever_width / 2)
    .hole(grip_hole_diameter, depth=lever_thickness)
)

# Mounting holes on far end (X=lever_length)
lever = (
    lever.faces(">X")
    .workplane()
    .center(lever_length - mount_hole_setback, lever_width / 2)
    .rarray(mount_hole_spacing, 0, 2, 1)
    .hole(mount_hole_diameter, depth=lever_thickness)
)

# Reinforcement rib placed on top of lever and fused
rib = (
    cq.Workplane("XY")
    .center(lever_length / 2, lever_width / 2)
    .rect(rib_length, rib_width)
    .extrude(rib_thickness)
    .translate((0, 0, lever_thickness))
)
lever = lever.union(rib)

result = lever

import cadquery as cq

# Parameter definitions
base_length = 80.0
base_width = 40.0
base_height = 12.0
notch_width = 10.0
notch_depth = 8.0
wall_thickness = 2.0
slot_width = 12.0
slot_length = 30.0
slot_offset_y = 5.0
pocket_width = 20.0
pocket_length = 30.0
pocket_depth = 4.0
mount_hole_diameter = 20.0
mount_hole_offset_x = 30.0
mount_hole_offset_y = 20.0
chamfer_size = 1.0

# Base outline with notch (composite profile)
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_width)
    .lineTo(base_length - notch_width, base_width)
    .lineTo(base_length - notch_width, base_width - notch_depth)
    .lineTo(base_length - notch_width - notch_depth, base_width - notch_depth)
    .lineTo(base_length - notch_width - notch_depth, 0)
    .close()
)

# Extrude base solid
base_solid = profile.extrude(base_height)

# Guide slot cut through from top
slot_cut = (
    base_solid.faces(">Z").workplane()
    .center(base_length/2, slot_offset_y)
    .rect(slot_width, slot_length)
    .cutBlind(-base_height)
)

# Recessed pocket on top surface
pocket_cut = (
    slot_cut.faces(">Z").workplane()
    .center(-base_length/4, 0)
    .rect(pocket_width, pocket_length)
    .cutBlind(-pocket_depth)
)

# Large mounting hole through side wall
mount_hole = (
    pocket_cut.faces("<X").workplane()
    .center(mount_hole_offset_x, mount_hole_offset_y)
    .hole(mount_hole_diameter)
)

# Apply shell to create hollow interior
hollow = mount_hole.shell(wall_thickness)

# Chamfer vertical edges for safety
final = hollow.edges("|Z").chamfer(chamfer_size)

result = final

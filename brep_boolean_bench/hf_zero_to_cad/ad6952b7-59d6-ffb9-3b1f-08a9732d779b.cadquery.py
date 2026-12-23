import cadquery as cq

outer_size = 80
height = 30
wall_thickness = 4
fillet_radius = 3
keypad_width = 40
keypad_height = 20
keypad_depth = 6
mount_hole_dia = 5
mount_hole_spacing = 30
vent_slot_width = 4
vent_slot_height = 20
vent_slot_spacing = 8
vent_slot_count = 4
cable_hole_dia = 8
tab_width = 20
tab_thickness = 2
tab_height = 12

# Base block
base = cq.Workplane('XY').box(outer_size, outer_size, height)

# Fillet outer edges before shell (includes bottom edges for safety)
base = base.edges().fillet(fillet_radius)

# Add mounting tab on +X side
base = (
    base
    .faces('>X')
    .workplane()
    .rect(tab_width, tab_thickness)
    .extrude(tab_height)
)

# Shell to create hollow interior
shelled = base.shell(-wall_thickness)

# Recessed keypad opening on top surface
shelled = (
    shelled
    .faces('>Z')
    .workplane()
    .rect(keypad_width, keypad_height)
    .cutBlind(keypad_depth)
)

# Mounting holes on right side (+X)
# Two holes vertically aligned
shelled = (
    shelled
    .faces('>X')
    .workplane()
    .rarray(0, mount_hole_spacing, 1, 2)
    .hole(mount_hole_dia)
)

# Ventilation slots on left side (-X)
vent_y_positions = [-(vent_slot_count-1)/2 * vent_slot_spacing + i*vent_slot_spacing for i in range(vent_slot_count)]
for y in vent_y_positions:
    shelled = (
        shelled
        .faces('<X')
        .workplane()
        .center(0, y)
        .rect(vent_slot_width, vent_slot_height)
        .cutBlind(wall_thickness)
    )

# Cable entry hole on back side (+Y)
result = (
    shelled
    .faces('>Y')
    .workplane()
    .hole(cable_hole_dia)
)

import cadquery as cq

# Parameters
base_length = 80.0
base_width = 50.0
base_height = 20.0
mount_hole_diameter = 5.0
mount_hole_offset = 10.0
rib_width = 8.0
rib_height = 6.0
rib_offset_y = 15.0
fillet_radius = 2.0

dovetail_slot_length = 60.0
slot_depth = 8.0
slot_top_width = 30.0
slot_offset_x = (base_length - dovetail_slot_length) / 2.0

# Base solid
base = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Mounting holes (four corners)
hole_positions = [
    (-base_length/2 + mount_hole_offset, -base_width/2 + mount_hole_offset),
    ( base_length/2 - mount_hole_offset, -base_width/2 + mount_hole_offset),
    ( base_length/2 - mount_hole_offset,  base_width/2 - mount_hole_offset),
    (-base_length/2 + mount_hole_offset,  base_width/2 - mount_hole_offset)
]
base = (
    base.faces('>Z')
        .workplane()
        .pushPoints(hole_positions)
        .hole(mount_hole_diameter)
)

# Underside ribs (two parallel ribs along length)
rib_profile = (
    cq.Workplane('XY')
    .rect(base_length, rib_width)
    .extrude(rib_height)
    .translate((0, rib_offset_y, -rib_height))
)
rib_profile_2 = rib_profile.mirror(mirrorPlane='XZ')
base = base.union(rib_profile).union(rib_profile_2)

# Fillet transition on top outer edges (before slot cut)
base = base.faces('>Z').edges().fillet(fillet_radius)

# Dovetail slot sketch on top face
slot = (
    cq.Workplane('XY')
    .center(slot_offset_x + dovetail_slot_length/2, 0)
    .polyline([
        (-dovetail_slot_length/2, base_height/2),
        (-dovetail_slot_length/2 + (dovetail_slot_length - slot_top_width)/2, base_height/2 - slot_depth),
        ( dovetail_slot_length/2 - (dovetail_slot_length - slot_top_width)/2, base_height/2 - slot_depth),
        ( dovetail_slot_length/2, base_height/2)
    ])
    .close()
    .extrude(-slot_depth)
)
base = base.cut(slot)

result = base
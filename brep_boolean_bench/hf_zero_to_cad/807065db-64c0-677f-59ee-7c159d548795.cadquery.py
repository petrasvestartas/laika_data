import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 8.0
pocket_size = 30.0
pocket_depth = 4.0
slot_length = 50.0
slot_width = 10.0
mount_hole_dia = 6.0
countersink_dia = 9.0
mount_hole_offset = 12.0
countersink_angle = 82.0
fillet_radius = 2.0
chamfer_distance = 1.5
rib_height = 3.0
rib_width = 12.0
rib_length = 50.0
rib_offset = 5.0

result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
    .edges("|Z")
    .chamfer(chamfer_distance)
)

result = (
    result.faces(">Z").workplane()
    .center(0, 0)
    .rect(pocket_size, pocket_size)
    .cutBlind(-pocket_depth)
)

result = (
    result.faces(">Z").workplane()
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-plate_thickness)
)

result = (
    result.faces(">Z").workplane()
    .center(0, 0)
    .rect(slot_width, slot_length)
    .cutBlind(-plate_thickness)
)

hole_positions = [
    ( plate_length/2 - mount_hole_offset,  plate_width/2 - mount_hole_offset),
    (-plate_length/2 + mount_hole_offset,  plate_width/2 - mount_hole_offset),
    (-plate_length/2 + mount_hole_offset, -plate_width/2 + mount_hole_offset),
    ( plate_length/2 - mount_hole_offset, -plate_width/2 + mount_hole_offset),
]
result = (
    result.faces(">Z").workplane()
    .pushPoints(hole_positions)
    .cskHole(mount_hole_dia, countersink_dia, countersink_angle)
)

rib1 = (
    cq.Workplane("XY")
    .center(-plate_length/2 + rib_offset + rib_width/2, 0)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)
rib2 = (
    cq.Workplane("XY")
    .center(plate_length/2 - rib_offset - rib_width/2, 0)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)
result = result.union(rib1).union(rib2)

result = result.faces(">Z").edges().fillet(fillet_radius)

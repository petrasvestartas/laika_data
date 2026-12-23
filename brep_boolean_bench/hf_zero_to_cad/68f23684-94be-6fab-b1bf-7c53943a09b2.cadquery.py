import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 8.0
rib_width = 8.0
rib_height = 12.0
rib_len_long = 45.0
rib_len_short = 30.0
chamfer_dist = 1.0
fillet_radius = 1.0
thread_hole_dia = 5.0
mount_hole_dia = 4.0
mount_offset = 10.0

base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
    .edges("|Z")
    .chamfer(chamfer_dist)
)

rib1 = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness)
    .center(-plate_length/2 + rib_width/2, 0)
    .rect(rib_width, rib_len_long)
    .extrude(rib_height)
    .edges("|Z")
    .fillet(fillet_radius)
)

rib2 = (
    cq.Workplane("XY")
    .workplane(offset=plate_thickness)
    .center(0, -plate_width/2 + rib_width/2)
    .rect(rib_width, rib_len_short)
    .extrude(rib_height)
    .edges("|Z")
    .fillet(fillet_radius)
)

combined = base.union(rib1).union(rib2)

combined = combined.faces(">Z").workplane().hole(thread_hole_dia)

mount_points = [
    (-plate_length/2 + mount_offset, -plate_width/2 + mount_offset),
    ( plate_length/2 - mount_offset, -plate_width/2 + mount_offset),
    ( plate_length/2 - mount_offset,  plate_width/2 - mount_offset),
    (-plate_length/2 + mount_offset,  plate_width/2 - mount_offset),
]

result = combined.faces(">Z").workplane().pushPoints(mount_points).hole(mount_hole_dia)

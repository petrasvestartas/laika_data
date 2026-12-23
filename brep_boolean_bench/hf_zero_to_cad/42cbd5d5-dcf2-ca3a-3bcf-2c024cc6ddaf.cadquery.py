import cadquery as cq

plate_length = 100.0
plate_width = 60.0
plate_thickness = 8.0
chamfer_dist = 2.0
tri_slot_width = 30.0
tri_slot_height = 25.0
boss_dia = 20.0
boss_height = 10.0
mount_hole_dia = 5.0
mount_margin = 10.0
rib_width = 12.0
rib_thickness = 4.0
rib_length = plate_length - 2 * mount_margin

result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

result = result.edges("|Z").chamfer(chamfer_dist)

tri_points = [
    (-tri_slot_width/2, -tri_slot_height/2),
    (tri_slot_width/2, -tri_slot_height/2),
    (0, tri_slot_height/2),
]
result = (
    result.faces(">Z")
    .workplane()
    .polyline(tri_points)
    .close()
    .cutBlind(-plate_thickness)
)

result = (
    result.faces(">Z")
    .workplane()
    .circle(boss_dia/2)
    .extrude(boss_height)
)

hole_positions = [
    (-plate_length/2 + mount_margin, -plate_width/2 + mount_margin),
    ( plate_length/2 - mount_margin, -plate_width/2 + mount_margin),
    (-plate_length/2 + mount_margin,  plate_width/2 - mount_margin),
    ( plate_length/2 - mount_margin,  plate_width/2 - mount_margin),
]
result = (
    result.faces("<Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_dia)
)

result = (
    result.faces("<Z")
    .workplane()
    .rect(rib_width, rib_length)
    .extrude(rib_thickness)
)

result = result.edges("|Z").chamfer(chamfer_dist/2)

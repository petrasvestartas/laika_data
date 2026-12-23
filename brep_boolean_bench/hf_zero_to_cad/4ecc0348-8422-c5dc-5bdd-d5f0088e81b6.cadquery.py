import cadquery as cq

outer_radius = 45
inner_bore_radius = 15
shell_thickness = 5
bearing_seat_height = 20
profile_height = 40
fillet_radius = 4
chamfer_distance = 2
mount_hole_radius = 3
mount_hole_distance = 30
mount_hole_diameter = mount_hole_radius * 2

profile = (
    cq.Workplane("XZ")
    .moveTo(inner_bore_radius, 0)
    .lineTo(inner_bore_radius, bearing_seat_height)
    .lineTo(outer_radius - fillet_radius, bearing_seat_height)
    .radiusArc((outer_radius, bearing_seat_height + fillet_radius), fillet_radius)
    .lineTo(outer_radius, profile_height)
    .lineTo(inner_bore_radius, profile_height)
    .close()
)

solid = profile.revolve()

shelled = solid.shell(shell_thickness)

shelled = shelled.edges().chamfer(chamfer_distance)

central_bore = cq.Workplane("XY").circle(inner_bore_radius).extrude(profile_height + 10)
shelled = shelled.cut(central_bore)

hole_positions = [
    (mount_hole_distance, 0),
    (-mount_hole_distance, 0),
    (0, mount_hole_distance),
    (0, -mount_hole_distance),
]
mounting_holes = (
    cq.Workplane("XY")
    .pushPoints(hole_positions)
    .circle(mount_hole_radius)
    .extrude(profile_height + 10)
)
shelled = shelled.cut(mounting_holes)

result = shelled
import cadquery as cq

outer_radius = 45.0
inner_radius = 20.0
slot_width = 6.0
disc_thickness = 8.0
sensor_cavity_width = 15.0
sensor_cavity_length = 25.0
sensor_cavity_depth = 5.0
mount_hole_diameter = 4.0
mount_hole_count = 6
mount_hole_radius = 30.0
boss_radius = 5.0
boss_height = 2.0
bottom_pocket_radius = 10.0
bottom_pocket_depth = 3.0
spoke_width = 4.0
spoke_count = 4

base = (
    cq.Workplane("XY")
    .sketch()
    .circle(outer_radius)
    .circle(inner_radius, mode="s")
    .rect(slot_width, outer_radius - inner_radius, mode="s")
    .finalize()
    .extrude(disc_thickness)
)

cavity = (
    base.faces(">Z")
    .workplane()
    .center(0, (outer_radius + inner_radius) / 2 - sensor_cavity_length / 2)
    .rect(sensor_cavity_width, sensor_cavity_length)
    .cutBlind(sensor_cavity_depth)
)

mount_holes = (
    cavity.faces(">Z")
    .workplane()
    .rarray(mount_hole_radius, 0, mount_hole_count, 1)
    .hole(mount_hole_diameter)
)

radial_slot = (
    mount_holes.faces(">Z")
    .workplane()
    .center((inner_radius + outer_radius) / 2, 0)
    .rect(4, outer_radius - inner_radius)
    .cutBlind(disc_thickness)
)

boss = (
    radial_slot.faces(">Z")
    .workplane()
    .center(0, 0)
    .circle(boss_radius)
    .extrude(boss_height)
)

with_boss = radial_slot.union(boss)

bottom_pocket = (
    with_boss.faces("<Z")
    .workplane()
    .center(0, 0)
    .circle(bottom_pocket_radius)
    .cutBlind(bottom_pocket_depth)
)

result = bottom_pocket
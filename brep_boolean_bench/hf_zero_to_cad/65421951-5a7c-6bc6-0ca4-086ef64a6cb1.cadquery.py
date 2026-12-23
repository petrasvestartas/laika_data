import cadquery as cq

outer_diameter = 80.0
inner_diameter = 30.0
thickness = 12.0
hub_diameter = 35.0
hub_height = 8.0
mounting_hole_diameter = 8.0
mounting_hole_radius = 40.0
central_bore_diameter = 12.0
chamfer_distance = 1.0
fillet_radius = 2.0
keyslot_width = 6.0
keyslot_depth = 4.0
keyslot_length = 20.0

outer_radius = outer_diameter / 2.0
inner_radius = inner_diameter / 2.0
hub_radius = hub_diameter / 2.0

profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, -thickness / 2.0)
    .lineTo(outer_radius, thickness / 2.0)
    .lineTo(hub_radius, thickness / 2.0)
    .lineTo(hub_radius, -thickness / 2.0)
    .close()
)

pulley_body = profile.revolve()

pulley_central = (
    pulley_body
    .faces(">Z")
    .workplane()
    .hole(central_bore_diameter)
)

pulley_mounts = (
    pulley_central
    .faces(">Z")
    .workplane()
    .polarArray(mounting_hole_radius, 0, 360 / 4, 4)
    .hole(mounting_hole_diameter)
)

keyslot = (
    cq.Workplane("XZ")
    .center(hub_radius, 0)
    .rect(keyslot_length, keyslot_width)
    .extrude(keyslot_depth)
)

pulley_keyed = pulley_mounts.cut(keyslot)

result = (
    pulley_keyed
    .faces(">Z")
    .edges()
    .fillet(fillet_radius)
)

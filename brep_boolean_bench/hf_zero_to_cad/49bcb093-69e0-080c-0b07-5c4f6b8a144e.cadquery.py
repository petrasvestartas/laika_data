import cadquery as cq

outer_radius = 40.0
length = 80.0
wall_thickness = 5.0
inner_radius = outer_radius - wall_thickness
groove_width = 12.0
groove_depth = 4.0
groove_length = length * 0.7
tap_hole_diameter = 6.0
tap_hole_depth = wall_thickness + 2.0
chamfer_size = 1.5
mount_hole_diameter = 4.0
mount_hole_spacing = 30.0
rib_width = 8.0
rib_height = wall_thickness
rib_length = length * 0.5

profile = (
    cq.Workplane("XY")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, length)
    .lineTo(inner_radius, length)
    .lineTo(inner_radius, 0)
    .close()
)
result = profile.revolve()

result = (
    result.faces(">X").first()
    .workplane()
    .center(0, (length - groove_length) / 2)
    .rect(groove_width, groove_length)
    .cutBlind(groove_depth)
)

result = (
    result.faces("<Y")
    .workplane()
    .hole(tap_hole_diameter, tap_hole_depth)
)

result = (
    result.faces(">X").first()
    .workplane()
    .rarray(mount_hole_spacing, 1, 2, 1)
    .hole(mount_hole_diameter)
)

result = (
    result.faces("<X").first()
    .workplane(offset=-wall_thickness/2)
    .center(0, (length - rib_length) / 2)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)

result = result.edges("|Y").chamfer(chamfer_size)

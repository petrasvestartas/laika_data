import cadquery as cq

outer_height = 60.0
outer_width = 80.0
flat_width = outer_width - outer_height
thickness = 20.0
wall_thickness = 4.0
draft_angle = 30.0
central_hole_d = 15.0
side_hole_d = 6.0
side_hole_offset = 25.0
rib_width = 6.0
rib_height = 10.0
rib_spacing = 12.0
fillet_radius = 1.0

half_height = outer_height / 2.0
flat_half = flat_width / 2.0
inner_radius = half_height - wall_thickness
inner_flat_half = flat_half - wall_thickness

outer_profile = (
    cq.Workplane('XY')
    .moveTo(-flat_half, -half_height)
    .lineTo(-flat_half, half_height)
    .threePointArc((flat_half, half_height), (flat_half, 0.0))
    .threePointArc((flat_half, -half_height), (-flat_half, -half_height))
    .close()
)

outer = outer_profile.extrude(thickness)

# Apply fillet to outer edges before internal cut
outer = outer.fillet(fillet_radius)

inner_profile = (
    cq.Workplane('XY')
    .moveTo(-inner_flat_half, -inner_radius)
    .lineTo(-inner_flat_half, inner_radius)
    .threePointArc((inner_flat_half, inner_radius), (inner_flat_half, 0.0))
    .threePointArc((inner_flat_half, -inner_radius), (-inner_flat_half, -inner_radius))
    .close()
)

inner_cavity = inner_profile.extrude(thickness, taper=draft_angle)

clamp_body = outer.cut(inner_cavity)

clamp_body = clamp_body.faces('<Z').workplane().hole(central_hole_d)

hole_positions = [
    (-flat_half / 2.0, side_hole_offset),
    (-flat_half / 2.0, -side_hole_offset),
    (flat_half / 2.0, side_hole_offset),
    (flat_half / 2.0, -side_hole_offset),
]
for x, y in hole_positions:
    clamp_body = (
        clamp_body.workplane(offset=thickness / 2.0)
        .center(x, y)
        .hole(side_hole_d)
    )

num_ribs = int((outer_height - 2 * rib_spacing) / (rib_width + rib_spacing))
for i in range(num_ribs):
    y_pos = -half_height + rib_spacing + i * (rib_width + rib_spacing) + rib_width / 2.0
    clamp_body = (
        clamp_body.faces('>Z').workplane()
        .center(0, y_pos)
        .rect(rib_height, rib_width)
        .extrude(wall_thickness)
    )

result = clamp_body
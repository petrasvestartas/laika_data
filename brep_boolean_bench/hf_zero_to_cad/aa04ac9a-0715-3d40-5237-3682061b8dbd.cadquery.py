import cadquery as cq

handle_length = 80.0
handle_height = 30.0
handle_thickness = 12.0
outer_wall_thickness = 3.0
fillet_radius = 2.0
groove_width = 8.0
groove_length = 20.0
groove_depth = 2.0
groove_position = 40.0
blind_hole_diameter = 6.0
blind_hole_depth = 20.0
rib_height = 6.0
rib_thickness = 4.0
rib_spacing = 15.0
chamfer_distance = 1.0

# Outer profile
wp = cq.Workplane("XY")
profile = (
    wp
    .moveTo(0, 0)
    .lineTo(handle_length, 0)
    .lineTo(handle_length, handle_height - fillet_radius)
    .radiusArc((handle_length - fillet_radius, handle_height), fillet_radius)
    .lineTo(fillet_radius, handle_height)
    .radiusArc((0, handle_height - fillet_radius), fillet_radius)
    .close()
)

result = profile.extrude(handle_thickness)

# Internal cavity for kevlar core
cavity = (
    cq.Workplane("XY")
    .moveTo(outer_wall_thickness, outer_wall_thickness)
    .lineTo(handle_length - outer_wall_thickness, outer_wall_thickness)
    .lineTo(handle_length - outer_wall_thickness, handle_height - outer_wall_thickness - fillet_radius)
    .radiusArc((handle_length - outer_wall_thickness - fillet_radius, handle_height - outer_wall_thickness), fillet_radius)
    .lineTo(outer_wall_thickness + fillet_radius, handle_height - outer_wall_thickness)
    .radiusArc((outer_wall_thickness, handle_height - outer_wall_thickness - fillet_radius), fillet_radius)
    .close()
)
result = result.cut(cavity.extrude(handle_thickness))

# External groove
groove = (
    cq.Workplane("XY")
    .center(groove_position, handle_height/2)
    .rect(groove_length, groove_width)
    .extrude(-groove_depth)
)
result = result.cut(groove)

# Blind tapped hole
blind_hole = (
    cq.Workplane("XY")
    .center(groove_position, handle_height/2)
    .circle(blind_hole_diameter/2)
    .extrude(-blind_hole_depth)
)
result = result.cut(blind_hole)

# Internal ribs for reinforcement
ribs = result
num_ribs = int(handle_length // rib_spacing)
for i in range(num_ribs):
    x_pos = outer_wall_thickness + rib_spacing/2 + i * rib_spacing
    rib = (
        cq.Workplane("XY")
        .center(x_pos, outer_wall_thickness + rib_height/2)
        .rect(rib_thickness, rib_height)
        .extrude(handle_thickness - 2*outer_wall_thickness)
    )
    ribs = ribs.union(rib)
result = ribs

# Fillet the leading edge of the handle (vertical edges at start face)
result = result.edges("|Z and <X").fillet(fillet_radius)

# Chamfer vertical edges
result = result.edges("|Z").chamfer(chamfer_distance)

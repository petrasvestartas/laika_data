import cadquery as cq

# Parameters (scaled within 100 units max)
socket_outer_dia = 30.0
socket_height = 40.0
shoulder_fillet = 2.0
central_hole_dia = 5.0
wall_thickness = 4.0
counterbore_dia = 15.0
counterbore_depth = 10.0
side_slot_width = 8.0
side_slot_height = 4.0
slot_depth = wall_thickness

outer_radius = socket_outer_dia / 2.0
inner_radius = central_hole_dia / 2.0 + wall_thickness
counterbore_radius = counterbore_dia / 2.0

# Build half-profile in XZ plane
profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, socket_height - shoulder_fillet)
    .threePointArc((outer_radius - shoulder_fillet, socket_height), (inner_radius, socket_height))
    .lineTo(inner_radius, counterbore_depth)
    .lineTo(counterbore_radius, counterbore_depth)
    .lineTo(counterbore_radius, 0)
    .close()
)

# Revolve profile around Z axis to create socket body
socket_body = profile.revolve()

# Central through hole (full depth) using cylinder cut
central_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(central_hole_dia / 2.0)
    .extrude(socket_height)
)
socket_body = socket_body.cut(central_cyl)

# Counterbore at top surface (limited depth) using cylinder cut
counterbore_cyl = (
    cq.Workplane("XY")
    .center(0, socket_height)
    .circle(counterbore_radius)
    .extrude(-counterbore_depth)
)
socket_body = socket_body.cut(counterbore_cyl)

# Side slot cut (rectangular pocket) positioned on side wall
slot = (
    cq.Workplane("XZ")
    .center(0, socket_height/2)
    .rect(side_slot_width, side_slot_height)
    .extrude(slot_depth)
    .translate((outer_radius - slot_depth/2, 0, 0))
)

result = socket_body.cut(slot)

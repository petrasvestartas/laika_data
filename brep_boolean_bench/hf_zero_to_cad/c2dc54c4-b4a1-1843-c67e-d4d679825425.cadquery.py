import cadquery as cq

# Parameters
rail_length = 80.0
outer_radius = 20.0
inner_radius = 8.0
bearing_seat_radius = 8.0
bearing_seat_depth = 5.0
bearing_seat_position = 40.0
set_screw_hole_dia = 4.0
set_screw_head_dia = 8.0
set_screw_head_depth = 2.0
set_screw_position = 12.0
fillet_radius = 2.0
rib_width = 4.0
rib_height = 12.0
rib_thickness = 2.0
rib_offset1 = 20.0
rib_offset2 = 60.0

# Base profile and revolve to create outer rail
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, rail_length)
    .lineTo(0, rail_length)
    .close()
)
rail_body = profile.revolve()

# Internal cavity
cavity = cq.Workplane("XZ").center(0, 0).circle(inner_radius).extrude(rail_length)
rail_body = rail_body.cut(cavity)

# Fillet outer rim (top edge) before other cuts
rail_body = rail_body.faces(">Z").edges().fillet(fillet_radius)

# Add external ribs for stiffness (projecting outward from outer surface)
for offset in (rib_offset1, rib_offset2):
    rib = (
        rail_body.faces(">X").first()
        .workplane()
        .center(0, offset)
        .rect(rib_width, rib_height)
        .extrude(rib_thickness)
    )
    rail_body = rail_body.union(rib)

# Bearing seat pocket on outer surface
rail_body = (
    rail_body.faces(">X").first()
    .workplane()
    .center(0, bearing_seat_position)
    .circle(bearing_seat_radius)
    .cutBlind(-bearing_seat_depth)
)

# Set screw through hole with counterbore for head
rail_body = (
    rail_body.faces(">X").first()
    .workplane()
    .center(0, set_screw_position)
    .hole(set_screw_hole_dia)
    .center(0, 0)
    .circle(set_screw_head_dia / 2)
    .cutBlind(set_screw_head_depth)
)

result = rail_body

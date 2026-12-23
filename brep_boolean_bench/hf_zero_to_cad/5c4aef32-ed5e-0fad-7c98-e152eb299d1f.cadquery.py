import cadquery as cq

cap_outer_diameter = 40.0
cap_height = 20.0
wall_thickness = 2.0
lip_height = 5.0
lip_transition_radius = 3.0
insert_diameter = 10.0
nut_diameter = 16.0
nut_depth = 4.0
rib_inner_radius = 8.0
rib_thickness = 0.8
rib_height = 6.0
pocket_width = 12.0
pocket_height = 8.0
pocket_depth = 2.0

inner_body_radius = (cap_outer_diameter / 2.0) - wall_thickness
lip_outer_radius = cap_outer_diameter / 2.0

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(inner_body_radius, 0)
    .lineTo(inner_body_radius, cap_height - lip_height)
    .threePointArc(
        (inner_body_radius + lip_transition_radius, cap_height - lip_height + lip_transition_radius),
        (lip_outer_radius, cap_height)
    )
    .lineTo(0, cap_height)
    .close()
)
cap_solid = profile.revolve()

cap_with_hole = (
    cap_solid.faces(">Z").workplane()
    .hole(nut_diameter, nut_depth)
    .hole(insert_diameter)
)

rib = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(rib_inner_radius + rib_thickness)
    .circle(rib_inner_radius)
    .extrude(rib_height)
    .translate((0, 0, rib_height / 2.0))
)
cap_with_rib = cap_with_hole.cut(rib)

pocket = (
    cap_with_rib.faces("<Z").workplane()
    .rect(pocket_width, pocket_height)
    .cutBlind(pocket_depth)
)

result = pocket

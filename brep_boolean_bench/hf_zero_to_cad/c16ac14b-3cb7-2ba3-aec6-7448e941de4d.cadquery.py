import cadquery as cq

knob_outer_radius = 30.0
knob_inner_hole_radius = 8.0
knob_height = 20.0
rib_outer_radius = 28.0
rib_inner_radius = 22.0
rib_height = 4.0
chamfer_distance = 1.0

# Base knob body created by revolving a profile
base_profile = (
    cq.Workplane("XZ")
    .moveTo(knob_inner_hole_radius, 0)
    .lineTo(knob_inner_hole_radius, knob_height)
    .lineTo(knob_outer_radius, knob_height)
    .lineTo(knob_outer_radius, 0)
    .close()
)

result = (
    base_profile
    .revolve()
    .tag("knob_body")
)

# Add concentric rib as a ring on top of the knob
rib = (
    cq.Workplane("XY")
    .circle(rib_outer_radius)
    .circle(rib_inner_radius)
    .extrude(rib_height)
    .translate((0, 0, knob_height))
)

result = result.union(rib)

# Central clearance hole through the knob
clearance_hole = (
    cq.Workplane("XY")
    .circle(knob_inner_hole_radius)
    .extrude(knob_height + rib_height)
)

result = result.cut(clearance_hole)

# Apply chamfer to top edge of rib and outer top edge of knob
result = result.edges("<<Z and (not |Z) ").chamfer(chamfer_distance)

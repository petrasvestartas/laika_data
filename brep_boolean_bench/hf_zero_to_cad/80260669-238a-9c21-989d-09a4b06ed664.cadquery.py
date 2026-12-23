import cadquery as cq

knob_outer_radius = 25.0
knob_body_height = 30.0
knob_shaft_radius = 8.0
knob_shaft_height = 10.0
counterbore_diameter = 12.0
counterbore_depth = 5.0
through_hole_diameter = 6.0
groove_radial_thickness = 3.0
groove_axial_depth = 2.0
groove_position_from_bottom = knob_body_height - 8.0
split_gap_width = 5.0
chamfer_distance = 0.8
fillet_radius = 0.5

# Base knob body
result = (
    cq.Workplane("XY")
    .circle(knob_outer_radius)
    .extrude(knob_body_height)
    .faces(">Z")
    .workplane()
    .tag("top_face")
)

# Central shaft for attachment
result = (
    result
    .workplaneFromTagged("top_face")
    .circle(knob_shaft_radius)
    .extrude(-knob_shaft_height)
)

# Counterbore and through hole
result = (
    result
    .faces("<Z")
    .workplane()
    .hole(counterbore_diameter, depth=counterbore_depth)
    .hole(through_hole_diameter, depth=knob_body_height)
)

# Split ring groove: cut a circular groove then split it with a rectangular slot
# Circular groove cutter (partial ring)
outer_groove_radius = knob_outer_radius - groove_radial_thickness / 2
circular_groove = (
    cq.Workplane("XY")
    .circle(outer_groove_radius)
    .extrude(groove_axial_depth)
    .translate((0, 0, groove_position_from_bottom))
)
# Split gap cutter (box) intersecting the groove
gap_cutter = (
    cq.Workplane("XY")
    .box(split_gap_width, knob_body_height * 2, groove_axial_depth * 1.5)
    .rotate((0, 0, 0), (0, 0, 1), 0)  # align with XY plane
    .translate((outer_groove_radius, 0, groove_position_from_bottom + groove_axial_depth / 2))
)
# Combine groove with split gap
groove_with_gap = circular_groove.cut(gap_cutter)

result = result.cut(groove_with_gap)

# Chamfer top outer edge and fillet inner shaft top edge
result = result.edges(">>Z").chamfer(chamfer_distance)
result = result.edges(">>Z").fillet(fillet_radius)

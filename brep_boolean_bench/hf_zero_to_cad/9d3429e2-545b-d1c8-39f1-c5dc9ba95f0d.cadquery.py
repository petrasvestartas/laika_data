import cadquery as cq

knob_base_radius = 20.0
knob_base_height = 5.0
knob_body_radius = 30.0
knob_body_height = 12.0
knob_transition_height = knob_base_height + knob_body_height + 2.0
knob_top_radius = 25.0
knob_top_cap_height = 3.0
knob_total_height = knob_transition_height + knob_top_cap_height
index_marker_width = 5.0
index_marker_height = 3.0
index_marker_depth = 2.0
index_marker_offset = 2.0
chamfer_distance = 1.0
m6_hole_diameter = 5.5
m6_hole_depth = 15.0

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(knob_base_radius, 0)
    .lineTo(knob_base_radius, knob_base_height)
    .lineTo(knob_body_radius, knob_base_height)
    .lineTo(knob_body_radius, knob_transition_height)
    .lineTo(knob_top_radius, knob_transition_height)
    .lineTo(knob_top_radius, knob_total_height)
    .lineTo(0, knob_total_height)
    .close()
)

revolved_knob = profile.revolve()

index_block = (
    cq.Workplane("XY")
    .box(index_marker_depth, index_marker_width, index_marker_height)
    .translate((knob_top_radius + index_marker_offset + index_marker_depth/2, 0, knob_total_height/2))
)

with_index = revolved_knob.union(index_block)

with_hole = (
    with_index
    .faces(">Z")
    .workplane()
    .hole(m6_hole_diameter, depth=m6_hole_depth)
)

result = (
    with_hole
    .edges()
    .chamfer(chamfer_distance)
)

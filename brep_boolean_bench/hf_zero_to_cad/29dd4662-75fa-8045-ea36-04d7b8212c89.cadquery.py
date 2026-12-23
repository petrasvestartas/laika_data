import cadquery as cq

# Parameters
base_diameter = 30.0
mid_diameter = 40.0
top_diameter = 25.0
total_height = 60.0
shoulder_height = 10.0
thread_section_height = 30.0
thread_pitch = 2.0
thread_turns = thread_section_height / thread_pitch
thread_depth = 2.0
chamfer_size = 1.0
set_screw_counterbore_diameter = 5.0
set_screw_counterbore_depth = 5.0

# Outer body by revolving a composite profile
outer_profile = (
    cq.Workplane("XZ")
    .moveTo(base_diameter/2, 0)
    .lineTo(base_diameter/2, shoulder_height)
    .lineTo(mid_diameter/2, shoulder_height)
    .lineTo(mid_diameter/2, shoulder_height + thread_section_height)
    .lineTo(top_diameter/2, total_height)
    .lineTo(base_diameter/2, total_height)
    .close()
)

outer_solid = outer_profile.revolve()

# Internal bore pre‑thread (cylinder)
inner_radius = (top_diameter/2) - thread_depth
bore_solid = (
    cq.Workplane("XY")
    .circle(inner_radius)
    .extrude(total_height)
)

# Helical thread cut using twistExtrude of a triangular profile
thread_profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .line(thread_depth, thread_pitch/2)
    .line(-thread_depth, thread_pitch/2)
    .close()
)

thread_cut = (
    thread_profile
    .twistExtrude(thread_section_height, 360*thread_turns)
)

# Combine internal cuts
internal_cuts = bore_solid.union(thread_cut)

# Apply cuts to outer body
spacer_body = outer_solid.cut(internal_cuts)

# Chamfer mouth at the top
spacer_body = spacer_body.faces(">Z").edges().chamfer(chamfer_size)

# Set‑screw counterbore on side
counterbore = (
    cq.Workplane("XY")
    .center(mid_diameter/2 - set_screw_counterbore_depth, 0)
    .circle(set_screw_counterbore_diameter/2)
    .extrude(set_screw_counterbore_depth)
)

result = spacer_body.cut(counterbore)

import cadquery as cq
bracket_length = 80
bracket_height = 40
profile_thickness = 12
depth = 10
wall_thickness = 3
slot_width = 2
num_slots = 5
slot_margin = 5
slot_spacing = (bracket_height - 2*slot_margin - num_slots*slot_width) / (num_slots - 1)
chamfer_dist = 1
profile = (
    cq.Workplane("XY")
    .moveTo(-bracket_length/2, -profile_thickness/2)
    .lineTo(bracket_length/2, -profile_thickness/2)
    .lineTo(bracket_length/2, profile_thickness/2)
    .lineTo(profile_thickness/2, profile_thickness/2)
    .lineTo(profile_thickness/2, bracket_height/2)
    .lineTo(-profile_thickness/2, bracket_height/2)
    .close()
)
solid = profile.extrude(depth)
solid_shelled = solid.shell(wall_thickness)
solid_chamfered = solid_shelled.edges().chamfer(chamfer_dist)
slot_pattern = (
    cq.Workplane("XY")
    .rarray(0, slot_spacing, 1, num_slots)
    .box(slot_width, wall_thickness, depth)
    .translate((0, profile_thickness/2 + bracket_height/2, 0))
)
result = solid_chamfered.cut(slot_pattern)

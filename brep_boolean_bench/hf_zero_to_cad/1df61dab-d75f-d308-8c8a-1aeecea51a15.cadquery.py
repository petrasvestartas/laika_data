import cadquery as cq

# Base dimensions
base_width = 70.0
base_depth = 30.0
base_thickness = 5.0
base_corner_radius = 3.0

# Clip dimensions
clip_body_width = 6.0
clip_wall_thickness = 2.0
clip_arm_height = 20.0
clip_boss_diameter = 15.0
clip_boss_height = 8.0
clip_fillet_radius = 1.0
clip_chamfer = 0.8
clearance_hole_diameter = 6.0
clearance_hole_depth = 12.0

# Base plate
base_plate = (
    cq.Workplane("XY")
    .rect(base_width, base_depth)
    .extrude(base_thickness)
    .edges("|Z")
    .fillet(base_corner_radius)
)

# Clip positioning
clip_y_center = base_depth / 2.0 + clip_wall_thickness / 2.0
clip_z_center = base_thickness - clip_arm_height / 2.0 + 1.0

# Clip body
clip_body = (
    cq.Workplane("XY")
    .box(clip_body_width, clip_wall_thickness, clip_arm_height)
    .translate((0, clip_y_center, clip_z_center))
)

# Compute boss placement ensuring overlap with clip body
clip_top_z = clip_z_center + clip_arm_height / 2.0
boss_embed = clip_boss_height * 0.3
boss_bottom_z = clip_top_z - boss_embed
boss_center_z = boss_bottom_z + clip_boss_height / 2.0

boss = (
    cq.Workplane("XY")
    .cylinder(clip_boss_diameter / 2.0, clip_boss_height)
    .edges("<Z")
    .fillet(clip_fillet_radius)
    .faces(">Z")
    .workplane()
    .hole(clearance_hole_diameter, depth=clearance_hole_depth)
    .edges("<Z")
    .chamfer(clip_chamfer)
    .translate((0, clip_y_center, boss_center_z))
)

result = base_plate.union(clip_body).union(boss)

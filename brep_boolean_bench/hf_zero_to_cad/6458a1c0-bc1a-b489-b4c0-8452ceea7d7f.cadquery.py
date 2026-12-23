import cadquery as cq

# Parameters (max dimension 100 units)
knob_outer_radius = 30.0
knob_height = 45.0
boss_radius = 12.0
boss_height = 10.0
groove_start = 30.0
groove_depth = 5.0
groove_width = 5.0
chamfer_dist = 1.5
shaft_hole_diameter = 12.0
mount_hole_diameter = 4.0
mount_hole_radius = 20.0
mount_hole_count = 3
rib_thickness = 2.0
rib_height = boss_height

# 2D profile for revolve (XZ plane)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(knob_outer_radius, 0)
    .lineTo(knob_outer_radius, groove_start)
    .lineTo(knob_outer_radius - groove_width, groove_start)
    .lineTo(knob_outer_radius - groove_width, groove_start + groove_depth)
    .lineTo(knob_outer_radius, groove_start + groove_depth)
    .lineTo(knob_outer_radius, knob_height)
    .lineTo(boss_radius, knob_height)
    .lineTo(boss_radius, knob_height - boss_height)
    .lineTo(0, knob_height - boss_height)
    .close()
)

# Revolve to create knob
result = profile.revolve()

# Central shaft hole through entire knob
result = result.faces("<<Z").workplane().hole(shaft_hole_diameter)

# Chamfer top outer edge (edges of top face)
result = result.faces(">Z").edges().chamfer(chamfer_dist)

# Mounting holes around the knob at mid‑boss height using patterned cylinders
mid_height = knob_height - boss_height / 2
for i in range(mount_hole_count):
    angle = i * 360 / mount_hole_count
    hole = (
        cq.Workplane("XY")
        .center(mount_hole_radius, 0)
        .rotate((0, 0, 0), (0, 0, 1), angle)
        .cylinder(knob_height, mount_hole_diameter / 2)
    )
    result = result.cut(hole)

# Add a reinforcing rib on outer cylinder (vertical)
rib = (
    cq.Workplane("XY")
    .center(knob_outer_radius - rib_thickness / 2, 0)
    .rect(rib_thickness, rib_height)
    .extrude(knob_height)
)
result = result.union(rib)

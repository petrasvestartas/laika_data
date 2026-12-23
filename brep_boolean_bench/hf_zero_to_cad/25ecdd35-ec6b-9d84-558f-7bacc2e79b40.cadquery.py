import cadquery as cq

# Parameters
rod_length = 80.0
rod_diameter = 20.0
rod_radius = rod_diameter / 2.0
tip_radius = rod_radius
rod_body_length = rod_length - tip_radius

groove_width = 2.0

groove_length = rod_body_length

slot_width = 3.0
slot_height = 4.0
slot_count = 4
slot_spacing = rod_body_length / (slot_count + 1)

chamfer_size = 0.5

# Base cylinder
cylinder = cq.Workplane("XY").circle(rod_radius).extrude(rod_body_length)

# Rounded tip (hemisphere)
tip = cq.Workplane("XY").sphere(tip_radius).translate((0, 0, rod_body_length))

body = cylinder.union(tip)

# Bearing retainer groove (rectangular channel on +X side)
groove_cut = (
    cq.Workplane("XY")
    .box(groove_width, rod_diameter, groove_length)
    .translate((rod_radius - groove_width / 2, 0, groove_length / 2))
)
body = body.cut(groove_cut)

# Clearance slots array on +X side
for i in range(slot_count):
    slot_z_center = (i + 1) * slot_spacing
    slot_cut = (
        cq.Workplane("XY")
        .box(slot_width, rod_diameter, slot_height)
        .translate((rod_radius - slot_width / 2, 0, slot_z_center))
    )
    body = body.cut(slot_cut)

# Chamfer vertical edges for safety
body = body.edges("|Z").chamfer(chamfer_size)

result = body
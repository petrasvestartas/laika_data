import cadquery as cq

# Dimensions (max 100 units overall)
body_length = 78.0
end_chamfer = 2.0
total_length = body_length + end_chamfer
base_radius = 5.0
bulge_radius = 8.0
first_taper = 10.0
bulge_section = 30.0
second_taper = 10.0
through_hole_diameter = 2.0
mount_hole_diameter = 3.0
mount_hole_spacing = 20.0
pocket_width = 6.0
pocket_depth = 5.0
pocket_position = 40.0

# 2D profile in XZ plane, revolve about Z axis
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, base_radius)
    .lineTo(first_taper, base_radius)
    .lineTo(first_taper + bulge_section/2.0, bulge_radius)
    .lineTo(first_taper + bulge_section, bulge_radius)
    .lineTo(first_taper + bulge_section + second_taper, base_radius)
    .lineTo(body_length, base_radius)
    .lineTo(total_length, 0)
    .close()
)

core = profile.revolve()

# Central through hole through axis
core = core.faces("<Z").workplane().hole(through_hole_diameter)

# Side pocket positioned along the length
core = (
    core.workplane(offset=pocket_position)
    .center(base_radius, 0)
    .rect(pocket_width, pocket_width)
    .cutBlind(-pocket_depth)
)

# Mounting holes on one end face (the non‑chamfered end)
core = (
    core.faces("<Z")
    .workplane()
    .pushPoints([(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)])
    .hole(mount_hole_diameter)
)

result = core

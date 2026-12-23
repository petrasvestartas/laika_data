import cadquery as cq

# Parameters
foot_total_height = 40
step_height = 15
base_height = 10
r_base = 20
r_step = 30
tab_thickness = 5
tab_width = 30
tab_length = 10
hole_diameter = 6
counterbore_diameter = 10
counterbore_depth = 5
hole_spacing = 20
chamfer_distance = 1

# Profile for revolve
profile = (
    cq.Workplane("XZ")
    .lineTo(r_base, 0)
    .lineTo(r_base, base_height)
    .lineTo(r_step, base_height)
    .lineTo(r_step, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)

# Revolve to create foot
foot = profile.revolve(360, (0, 0, 0), (0, 1, 0))
foot = foot.edges().chamfer(chamfer_distance)

# Tab solid creation
tab_solid = (
    cq.Workplane("YZ")
    .rect(tab_width, tab_length)
    .extrude(tab_thickness)
)

# Position tabs on side surface
tab_base_z = base_height + step_height / 2
x_offset = r_step - tab_thickness / 2  # embed half thickness inside foot

tab1 = tab_solid.translate((x_offset, -hole_spacing/2, tab_base_z))
tab2 = tab_solid.translate((x_offset, hole_spacing/2, tab_base_z))

combined = foot.union(tab1).union(tab2)

# Counterbored holes on top face
result = (
    combined
    .faces(">Z")
    .workplane()
    .pushPoints([(0, -hole_spacing/2), (0, hole_spacing/2)])
    .cboreHole(counterbore_diameter, hole_diameter, counterbore_depth)
)

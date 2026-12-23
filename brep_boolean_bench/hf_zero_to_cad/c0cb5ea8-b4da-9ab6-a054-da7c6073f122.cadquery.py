import cadquery as cq

# Parameters
outer_diameter = 30.0
spacer_thickness = 5.0
central_hole_diameter = 6.0
counterbore_diameter = 10.0
counterbore_depth = 2.5
knurl_bump_radius = 1.0
num_knurl = 12
chamfer_distance = 0.3

outer_radius = outer_diameter / 2.0

# Base cylinder (spacer)
base = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(spacer_thickness)
)

# Counterbore hole through the top face
base = (
    base
    .faces(">Z")
    .workplane()
    .cboreHole(central_hole_diameter, counterbore_diameter, counterbore_depth, spacer_thickness)
)

# Chamfer top outer edge
base = base.edges(">Z").chamfer(chamfer_distance)

# Knurl bumps around periphery with slight penetration for fusion
knurl = cq.Workplane("XY")
angle_step = 360.0 / num_knurl
for i in range(num_knurl):
    angle = i * angle_step
    bump = (
        cq.Workplane("XY")
        .circle(knurl_bump_radius)
        .extrude(spacer_thickness)
        .translate((outer_radius - knurl_bump_radius, 0, 0))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    knurl = knurl.union(bump)

# Fuse knurl bumps with base
result = base.union(knurl)

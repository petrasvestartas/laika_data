import cadquery as cq

# Parameters
length = 30.0
outer_diameter = 40.0
inner_diameter = 20.0
set_screw_diameter = 4.0
set_screw_depth = 6.0
chamfer_size = 0.8
pocket_width = 8.0
pocket_height = 4.0
pocket_depth = 2.0
boss_radius = 5.0
boss_height = 4.0

outer_radius = outer_diameter / 2.0
inner_radius = inner_diameter / 2.0
wall_thickness = outer_radius - inner_radius

# Composite sketch: outer cylinder with inner bore
result = (
    cq.Workplane("XY")
    .sketch()
    .circle(outer_radius)
    .circle(inner_radius)
    .finalize()
    .extrude(length)
)

# Blind set‑screw holes on the top face, arranged symmetrically
result = (
    result.faces("+Z")
    .workplane()
    .polarArray(radius=outer_radius - wall_thickness / 2.0, startAngle=0, count=4, angle=360)
    .circle(set_screw_diameter / 2.0)
    .cutBlind(set_screw_depth)
)

# Recessed pocket on the top face for a wrench socket
result = (
    result.faces("+Z")
    .workplane(offset=2.0)
    .center(-outer_radius / 2.0, 0)
    .rect(pocket_width, pocket_height)
    .cutBlind(pocket_depth)
)

# Central boss on top face for added stiffness
boss = (
    cq.Workplane("XY")
    .circle(boss_radius)
    .extrude(boss_height)
    .translate((0, 0, length))
)
result = result.union(boss)

# Chamfer all edges for safety and handling
result = result.edges().chamfer(chamfer_size)

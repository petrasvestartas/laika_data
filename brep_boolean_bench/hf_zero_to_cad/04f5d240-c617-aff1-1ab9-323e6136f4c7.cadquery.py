import cadquery as cq

outer_radius = 15.0
wall_thickness = 2.0
inner_radius = outer_radius - wall_thickness
elbow_offset = 40.0
boss_radius = 8.0
boss_height = 6.0
bolt_hole_diameter = 4.0
relief_width = 8.0
relief_depth = 4.0
relief_length = 12.0

outer_elbow = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .transformed(offset=(elbow_offset, 0, 0), rotate=cq.Vector(0, -90, 0))
    .circle(outer_radius)
    .loft()
)
inner_elbow = (
    cq.Workplane("XY")
    .circle(inner_radius)
    .transformed(offset=(elbow_offset, 0, 0), rotate=cq.Vector(0, -90, 0))
    .circle(inner_radius)
    .loft()
)
pipe_elbow = outer_elbow.cut(inner_elbow)

boss = (
    pipe_elbow.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .circle(boss_radius)
    .extrude(boss_height)
)
bolt = (
    boss.faces(">Z")
    .workplane()
    .hole(bolt_hole_diameter)
)
pipe_elbow = pipe_elbow.union(bolt)

relief = (
    pipe_elbow.faces(">X")
    .workplane(offset=-relief_depth/2)
    .rect(relief_width, relief_length)
    .cutBlind(-relief_depth)
)
result = relief

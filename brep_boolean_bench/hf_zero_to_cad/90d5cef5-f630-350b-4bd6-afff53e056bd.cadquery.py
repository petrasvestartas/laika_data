import cadquery as cq

rail_length = 80.0
rail_width = 30.0
rail_height = 10.0
wall_thickness = 2.0
cavity_width = 20.0
cavity_height = 6.0
cavity_depth = rail_height - wall_thickness
boss_diameter = 8.0
boss_depth = 4.0
boss_offset = 15.0
bolt_hole_diameter = 3.0
chamfer_distance = 1.0

base = (
    cq.Workplane("XZ")
    .sketch()
    .rect(rail_width, rail_height, mode="a")
    .circle(boss_diameter / 2, mode="s")
    .finalize()
    .extrude(rail_length)
)

cavity_cut = (
    base
    .faces(">Z")
    .workplane()
    .rect(cavity_width, cavity_height, centered=True)
    .cutBlind(-cavity_depth)
)

boss_recess = (
    cavity_cut
    .faces("<Z")
    .workplane()
    .center(0, -rail_length/2 + boss_offset)
    .circle(boss_diameter/2)
    .cutBlind(-boss_depth)
)

bolt_hole = (
    boss_recess
    .faces("<Z")
    .workplane()
    .center(0, -rail_length/2 + boss_offset)
    .hole(bolt_hole_diameter)
)

result = bolt_hole.edges("|Z").chamfer(chamfer_distance)

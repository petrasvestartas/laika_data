import cadquery as cq

arm_length = 80.0
arm_outer_radius = 15.0
boss_diameter = 6.0
boss_length = 30.0
boss_offset = 5.0
hole_diameter = 4.0
countersink_diameter = 7.0
countersink_angle = 82.0
fillet_radius = 1.5
slot_width = 4.0
slot_depth = arm_outer_radius / 2.0

profile = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .lineTo(arm_outer_radius, 0)
    .lineTo(arm_outer_radius, arm_length)
    .lineTo(0, arm_length)
    .close()
)

arm_solid = profile.revolve(360)

boss = (
    cq.Workplane('XY')
    .circle(boss_diameter / 2.0)
    .extrude(boss_length)
    .translate((boss_offset, 0, (arm_length - boss_length) / 2.0))
)

arm_with_boss = arm_solid.union(boss)

result_with_hole = (
    arm_with_boss.faces('>X').first()
    .workplane(centerOption='CenterOfMass')
    .cskHole(hole_diameter, countersink_diameter, countersink_angle, arm_length)
)

result_fillet = result_with_hole.edges().fillet(fillet_radius)

slot_cut = (
    cq.Workplane('XY')
    .box(slot_width, slot_depth, arm_length)
    .translate((-slot_depth / 2, 0, arm_length / 2))
)

result = result_fillet.cut(slot_cut)

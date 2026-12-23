import cadquery as cq

outer_diameter = 80
inner_diameter = 30
thickness = 8
outer_fillet_radius = 2
mount_hole_dia = 6
boss_diameter = 20
boss_height = 4
pocket_diameter = 12
pocket_depth = 3
rib_width = 6
rib_height = 3
rib_length = (outer_diameter - inner_diameter) / 2 - 5
rib_count = 6
slot_width = 4
slot_length = 30
slot_count = 6

result = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .center(outer_diameter / 2 - 12, 0)
    .rect(12, 5)
    .center(-(outer_diameter / 2 - 12), 0)
    .extrude(thickness)
    .faces('>Z')
    .workplane()
    .hole(inner_diameter)
    # central boss with blind pocket
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .circle(pocket_diameter / 2)
    .cutBlind(pocket_depth)
    # weight reduction slots (cut before ribs)
    .faces('>Z')
    .workplane()
    .polarArray(0, 0, 360, slot_count)
    .rect(slot_width, slot_length)
    .cutBlind(thickness / 2)
    # radial ribs
    .faces('>Z')
    .workplane()
    .polarArray(0, 0, 360, rib_count)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
    # mounting holes
    .faces('>Z')
    .workplane()
    .polarArray(0, 0, 360, 4)
    .hole(mount_hole_dia)
    # outer edge fillet
    .edges('|Z')
    .fillet(outer_fillet_radius)
)

import cadquery as cq
outer_diameter = 80
base_height = 20
thin_wall_thickness = 3
boss_diameter = 20
boss_height = 30
slot_width = 14
slot_depth = 8
base = cq.Workplane('XY').circle(outer_diameter/2).extrude(base_height)
thin_wall = base.shell(-thin_wall_thickness)
boss = (cq.Workplane('XY')
        .circle(boss_diameter/2)
        .extrude(boss_height)
        .translate((0,0,base_height)))
slot_prism = (cq.Workplane('XY')
        .rect(slot_width, slot_depth)
        .extrude(base_height+boss_height)
        .translate((outer_diameter/2 - slot_width/2 - slot_depth/2, 0, (base_height+boss_height)/2)))
result = thin_wall.union(boss).cut(slot_prism)

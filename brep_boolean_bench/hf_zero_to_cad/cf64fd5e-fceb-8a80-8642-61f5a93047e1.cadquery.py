import cadquery as cq

inner_diam = 11.2
outer_diam = 25.0
height = 10.0
shell_thickness = (outer_diam - inner_diam) / 2
slot_width = 4.5
slot_length = 12.0
slot_depth = 2.0
chamfer_dist = 0.4
set_screw_dia = 3.0
groove_dia = 8.0
groove_depth = 1.0
boss_width = 6.0
boss_height = 4.0
boss_offset = outer_diam / 4
rib_width = 2.0
rib_height = 5.0
rib_spacing = 8.0

base = cq.Workplane('XY').circle(outer_diam / 2).extrude(height)
collar = base.shell(shell_thickness)
collar = collar.edges().chamfer(chamfer_dist)
collar = collar.workplane().hole(set_screw_dia)
slot_block = cq.Workplane('XY').rect(slot_width, slot_length).extrude(slot_depth)
slot1 = slot_block.translate((outer_diam/2 - slot_depth/2, 0, height/2))
slot2 = slot_block.rotate((0,0,0), (0,0,1), 180).translate((outer_diam/2 - slot_depth/2, 0, height/2))
collar = collar.cut(slot1).cut(slot2)
collar = collar.faces('>Z').workplane().circle(groove_dia / 2).cutBlind(-groove_depth)
collar = collar.faces('>Z').workplane().center(boss_offset, 0).rect(boss_width, boss_height).extrude(boss_height)
collar = collar.faces('>Z').workplane().pushPoints([(-rib_spacing/2, 0), (rib_spacing/2, 0)]).rect(rib_width, rib_height).cutBlind(-rib_height)
result = collar
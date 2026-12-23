import cadquery as cq
panel_width = 80.0
panel_height = 60.0
panel_thickness = 4.0
chamfer_size = 0.5
hole_diameter = 5.0
hole_spacing_x = 20.0
hole_spacing_y = 15.0
rows = 2
cols = 4
# Base plate with central recessed pocket and side boss
base = cq.Workplane('XY')
# outer rectangle
base = base.rect(panel_width, panel_height, forConstruction=False).extrude(panel_thickness)
# recessed pocket in middle 40x20, depth 2
pocket_width = 40.0
pocket_height = 20.0
pocket_depth = 2.0
base = base.faces('>Z').workplane().center(0,0).rect(pocket_width, pocket_height).cutBlind(-pocket_depth)
# side boss cylindrical protrusion for connector, radius 5, height 3, placed near left edge
boss_radius = 5.0
boss_height = 3.0
boss_offset_x = -panel_width/2 + 10.0
boss_offset_y = 0.0
base = base.faces('>Z').workplane().center(boss_offset_x, boss_offset_y).circle(boss_radius).extrude(boss_height)
# pattern of M4 socket head cap screw holes (countersunk)
# assume clearance hole diameter hole_diameter, and counterbore radius 3.0, depth 2.0
counterbore_radius = 3.0
counterbore_depth = 2.0
start_x = -((cols-1)*hole_spacing_x)/2
start_y = -((rows-1)*hole_spacing_y)/2
for i in range(cols):
    for j in range(rows):
        x = start_x + i*hole_spacing_x
        y = start_y + j*hole_spacing_y
        base = base.faces('<Z').workplane().center(x, y).hole(hole_diameter, depth=panel_thickness)
        # add counterbore on top surface
        base = base.faces('>Z').workplane().center(x, y).cskHole(counterbore_radius*2, hole_diameter, counterbore_depth)
# chamfer top edges
result = base.faces('>Z').edges().chamfer(chamfer_size)

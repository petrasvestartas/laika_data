import cadquery as cq
base_length = 80
base_width = 80
base_thickness = 10
pocket_margin = 30
pocket_depth = 8
shell_thickness = 2
clearance_hole_dia = 8.5
hole_pattern_radius = 30
chamfer_size = 1
rib_width = 5
rib_height = 3
rib_spacing = 20
boss_dia = 10
boss_height = 4
base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)
# central pocket created by shell
pocket_body = cq.Workplane('XY').rect(pocket_margin, pocket_margin).extrude(pocket_depth).shell(-shell_thickness)
pocket_body = pocket_body.translate((0, 0, base_thickness - pocket_depth))
base = base.union(pocket_body)
# clearance holes around center
base = base.faces('>Z').workplane().polarArray(radius=hole_pattern_radius, count=8, startAngle=0, angle=360).hole(clearance_hole_dia)
# central mounting boss
boss = cq.Workplane('XY').circle(boss_dia/2).extrude(boss_height).translate((0, 0, base_thickness))
base = base.union(boss)
# ribs on underside
rib_count_y = int((base_width - rib_width) // rib_spacing) + 1
ribs = cq.Workplane('XY').rarray(xCount=2, yCount=rib_count_y, xSpacing=base_length - rib_width, ySpacing=rib_spacing).rect(rib_width, rib_width).extrude(-rib_height)
base = base.union(ribs)
# chamfer outer edges
result = base.edges().chamfer(chamfer_size)

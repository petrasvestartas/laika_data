import cadquery as cq
panel_width = 80
panel_height = 100
panel_thickness = 4
boss_base_size = 30
boss_height = 6
boss_hole_diameter = 5
radial_hole_count = 12
radial_hole_diameter = 5
radial_hole_radius = 30
linear_hole_count = 4
linear_hole_spacing = 15
linear_hole_diameter = 4
chamfer_size = 0.5
rib_thickness = 1
rib_width = 5
rib_length = panel_width - 10
result = cq.Workplane('XY').box(panel_width, panel_height, panel_thickness, centered=True)
# central boss base
boss = cq.Workplane('XY').workplane(offset=panel_thickness/2).rect(boss_base_size, boss_base_size).extrude(boss_height)
# boss clearance hole
boss = boss.faces('>Z').workplane().hole(boss_hole_diameter)
result = result.union(boss)
# radial clearance holes around boss
result = result.faces('>Z').workplane().polarArray(radius=radial_hole_radius, startAngle=0, angle=360, count=radial_hole_count).hole(radial_hole_diameter)
# linear row of connector holes near top edge
wp = result.faces('>Z').workplane().center(- (linear_hole_spacing*(linear_hole_count-1))/2, panel_height/2 - 10)
result = wp.rarray(linear_hole_spacing, 0, linear_hole_count, 1).hole(linear_hole_diameter)
# add ribs on underside for stiffness
result = result.faces('<Z').workplane().rect(rib_width, rib_length).extrude(rib_thickness)
# chamfer outer edges top and bottom
result = result.faces('>Z').edges().chamfer(chamfer_size)
result = result.faces('<Z').edges().chamfer(chamfer_size)

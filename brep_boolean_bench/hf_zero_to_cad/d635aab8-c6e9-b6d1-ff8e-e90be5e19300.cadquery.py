import cadquery as cq

outer_diameter = 80.0
thickness = 10.0
wall_thickness = 1.0
central_hole_diameter = 20.0
outer_fillet_radius = 2.0
emboss_height = 1.5
pattern_radius = outer_diameter/2 - 5.0
boss_radius = 10.0

base_disc = cq.Workplane('XY').circle(outer_diameter/2).extrude(thickness)
emboss_star = cq.Workplane('XY').workplane(offset=thickness).polygon(5, pattern_radius).extrude(emboss_height)
emboss_boss = cq.Workplane('XY').workplane(offset=thickness).circle(boss_radius).extrude(emboss_height)
pattern = emboss_star.union(emboss_boss)
combined = base_disc.union(pattern)
hollow = combined.shell(-wall_thickness)
with_hole = hollow.faces('>Z').workplane().hole(central_hole_diameter)
final = with_hole.edges('|Z').fillet(outer_fillet_radius)
result = final

import cadquery as cq

bracket_width = 80.0
bracket_thickness = 10.0
bracket_length = 60.0
boss_outer_diameter = 30.0
boss_wall_thickness = 5.0
boss_height = 40.0
drill_hole_diameter = 10.0
fillet_radius = 2.0
mount_hole_diameter = 6.0
mount_hole_spacing = 40.0
chamfer_size = 1.0
rib_thickness = 5.0
rib_height = 20.0

base = cq.Workplane("XY").box(bracket_width, bracket_thickness, bracket_length)
base = base.edges("<Z or >Z").chamfer(chamfer_size)
mount_pts = [(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)]
base = base.faces(">Y").workplane().pushPoints(mount_pts).hole(mount_hole_diameter)
rib = (base.faces(">X").workplane(centerOption='CenterOfBoundBox')
        .rect(rib_thickness, rib_height)
        .extrude(bracket_length))
base = base.union(rib)
outer_cyl = (cq.Workplane("XY").center(0, 0).circle(boss_outer_diameter/2).extrude(boss_height))
inner_cyl = (cq.Workplane("XY").center(0, 0).circle((boss_outer_diameter/2)-boss_wall_thickness).extrude(boss_height))

boss = outer_cyl.cut(inner_cyl)
boss = boss.faces("<Z").workplane().hole(drill_hole_diameter)
# Apply fillet to all edges, ensuring inner radius gets a fillet
boss = boss.edges().fillet(fillet_radius)
# Position boss on top of base plate
boss = boss.translate((0, 0, bracket_length/2))
result = base.union(boss)

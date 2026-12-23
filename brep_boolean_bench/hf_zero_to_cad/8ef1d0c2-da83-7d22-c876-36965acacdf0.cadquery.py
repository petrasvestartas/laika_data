import cadquery as cq

wall_thickness = 3.0
part_thickness = 8.0
leg_length = 80.0
leg_width = 30.0
corner_radius = 5.0
rib_width = 10.0
rib_thickness = 2.0
hole_diameter = 5.5
hole_chamfer = 1.0
edge_chamfer = 1.0

vertical = cq.Workplane('XY').box(leg_width, leg_length, part_thickness)
horizontal = cq.Workplane('XY').box(leg_length, leg_width, part_thickness).translate((leg_length/2, -leg_width/2, 0))
outer = vertical.union(horizontal)
outer = outer.shell(-wall_thickness)

rib1 = cq.Workplane('XY').box(rib_width, rib_thickness, part_thickness - 2*wall_thickness).translate((wall_thickness + rib_width/2, wall_thickness + rib_thickness/2, wall_thickness))
rib2 = cq.Workplane('XY').box(rib_thickness, rib_width, part_thickness - 2*wall_thickness).translate((wall_thickness + rib_thickness/2, wall_thickness + rib_width/2, wall_thickness))
outer = outer.union(rib1).union(rib2)

hole_center_x = wall_thickness + leg_width/2
hole_center_y = wall_thickness + leg_width/2
hole_cyl = cq.Workplane('XY').center(hole_center_x, hole_center_y).circle(hole_diameter/2).extrude(part_thickness*2).translate((0, 0, -part_thickness))
outer = outer.cut(hole_cyl)
outer = outer.edges("|Z").chamfer(edge_chamfer)

result = outer
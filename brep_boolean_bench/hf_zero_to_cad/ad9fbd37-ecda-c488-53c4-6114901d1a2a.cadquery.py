import cadquery as cq

arm_length = 40
arm_width = 12
thickness = 10
hub_diameter = 20
cavity_radius = 6
clearance_hole_dia = 6
corner_chamfer = 1
fillet_radius = 0.5
boss_dia = 8
boss_height = 5
rib_height = 2
rib_width = 6

central_cyl = cq.Workplane("XY").circle(hub_diameter/2).extrude(thickness)
box_x = cq.Workplane("XY").box(arm_length*2 + hub_diameter, arm_width, thickness)
box_y = cq.Workplane("XY").box(arm_width, arm_length*2 + hub_diameter, thickness)
cross = central_cyl.union(box_x).union(box_y)

cavity = cq.Workplane("XY").circle(cavity_radius).extrude(thickness)
cross = cross.cut(cavity)

hole_radius = clearance_hole_dia/2
offset = hub_diameter/2 + arm_length
hole = cq.Workplane("XY").circle(hole_radius).extrude(thickness+2)
cross = (cross
         .cut(hole.translate(( offset, 0, 0)))
         .cut(hole.translate((-offset, 0, 0)))
         .cut(hole.translate((0,  offset, 0)))
         .cut(hole.translate((0, -offset, 0)))
        )

boss = cq.Workplane("XY").circle(boss_dia/2).extrude(boss_height)
cross = (cross
         .union(boss.translate(( hub_diameter/4, hub_diameter/4, thickness/2 + boss_height/2)))
         .union(boss.translate((-hub_diameter/4, hub_diameter/4, thickness/2 + boss_height/2)))
         .union(boss.translate(( hub_diameter/4,-hub_diameter/4, thickness/2 + boss_height/2)))
         .union(boss.translate((-hub_diameter/4,-hub_diameter/4, thickness/2 + boss_height/2)))
        )

rib = cq.Workplane("XY").box(rib_width, arm_width, rib_height)
cross = (cross
         .union(rib.translate((0, 0, -rib_height/2)))
        )

cross = cross.faces(">Z").edges().chamfer(corner_chamfer)

cross = cross.faces(">Z").edges().fillet(fillet_radius)

result = cross
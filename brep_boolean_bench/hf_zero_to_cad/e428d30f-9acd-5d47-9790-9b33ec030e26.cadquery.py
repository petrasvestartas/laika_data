import cadquery as cq
import math
bore_diameter = 12.2
collar_width = 10.0
outer_diameter = 30.0
step_depth = 2.0
step_height = 2.0
chamfer_size = 0.9
blind_hole_diameter = 2.0
blind_hole_depth = 3.0
set_screw_diameter = 3.0
countersink_angle = 82.0
countersink_depth = (set_screw_diameter/2)/math.tan(math.radians(countersink_angle/2))
wp = cq.Workplane('XZ')
profile = (wp.moveTo(bore_diameter/2, 0)
           .lineTo(bore_diameter/2, collar_width/2 - step_height/2)
           .lineTo(outer_diameter/2 - step_depth, collar_width/2 - step_height/2)
           .lineTo(outer_diameter/2 - step_depth, collar_width/2 + step_height/2)
           .lineTo(bore_diameter/2, collar_width/2 + step_height/2)
           .lineTo(bore_diameter/2, collar_width)
           .lineTo(outer_diameter/2, collar_width)
           .lineTo(outer_diameter/2, 0)
           .close())
base = profile.revolve(360)
base = base.faces('>X').edges().chamfer(chamfer_size)
# radial blind set‑screw pocket on inner bore wall
set_screw_pocket = (cq.Workplane('YZ')
                    .circle(set_screw_diameter/2)
                    .extrude(countersink_depth)
                    .translate((bore_diameter/2, 0, collar_width*0.75)))
base = base.cut(set_screw_pocket)
# blind holes on outer side (radial orientation)
hole_cyl = (cq.Workplane('YZ')
            .circle(blind_hole_diameter/2)
            .extrude(blind_hole_depth))
hole_position = outer_diameter/2 - blind_hole_depth/2
hole_base = hole_cyl.translate((hole_position, 0, collar_width/2))
hole_solid = hole_base
for i in range(1, 4):
    rotated = hole_base.rotate((0, 0, 0), (0, 0, 1), i*90)
    hole_solid = hole_solid.union(rotated)
result = base.cut(hole_solid)

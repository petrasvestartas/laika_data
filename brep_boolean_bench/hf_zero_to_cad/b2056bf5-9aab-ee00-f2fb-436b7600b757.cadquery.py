import cadquery as cq, math
base_width=50
base_depth=30
base_thickness=5
base_corner_radius=2
leaf_radius=20
leaf_angle=120
leaf_width=4
leaf_thickness=2
clearance_hole_diameter=6
clearance_hole_center_x=0
clearance_hole_center_y=-5
chamfer_size=0.5
fillet_radius=2
# base
base = (cq.Workplane('XY')
        .rect(base_width, base_depth)
        .extrude(base_thickness)
        .edges('|Z')
        .fillet(base_corner_radius)
       )
# leaf spring path
start_angle = -leaf_angle/2
end_angle = leaf_angle/2
start = (leaf_radius*math.cos(math.radians(start_angle)), leaf_radius*math.sin(math.radians(start_angle)))
end = (leaf_radius*math.cos(math.radians(end_angle)), leaf_radius*math.sin(math.radians(end_angle)))
mid = (leaf_radius,0)
path = (cq.Workplane('XY')
        .moveTo(*start)
        .threePointArc(mid, end)
        .wire())
# sweep leaf
leaf = (cq.Workplane('XY')
        .center(*start)
        .transformed(offset=(0,0,base_thickness), rotate=(90,0,0))
        .rect(leaf_width, leaf_thickness)
        .sweep(path, transition='round')
       )
# combine
result = base.union(leaf)
# clearance hole drilled through leaf and base
result = (result
          .faces('>Z')
          .workplane()
          .center(clearance_hole_center_x, clearance_hole_center_y)
          .hole(clearance_hole_diameter)
         )
# chamfer top edges of leaf
result = (result
          .edges('>Z')
          .chamfer(chamfer_size)
         )

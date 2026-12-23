import cadquery as cq
solid = cq.Workplane('XY').box(20,20,10)
split_top = solid.split(cq.Plane.YZ, True)
split_bottom = solid.split(cq.Plane.YZ, False)
result = split_top.union(split_bottom.translate((1,0,0)))

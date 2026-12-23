import cadquery as cq
box = cq.Workplane('XY').box(10,10,5, centered=False).edges().chamfer(1.0)
result = box
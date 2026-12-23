import cadquery as cq
result = cq.Workplane('XY').box(10,10,1)
result = result.faces('>Z').workplane().polarArray(count=6, radius=5, startAngle=0, angle=360).hole(1)

import cadquery as cq
length = 80
width = 20
thickness = 8
chamfer = 0.8
arm = (cq.Workplane('XY')
       .rect(width, thickness)
       .extrude(length)
       .edges('|Z').chamfer(chamfer))
result = arm
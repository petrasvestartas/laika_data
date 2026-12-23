import cadquery as cq
block = cq.Workplane('XY').rect(20,20).extrude(10)
result = block.shell(-2)

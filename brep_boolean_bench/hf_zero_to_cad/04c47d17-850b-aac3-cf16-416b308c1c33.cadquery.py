import cadquery as cq
outer=80.0
thick=10.0
fil=2.0
part=cq.Workplane('XY').rect(outer, outer).extrude(thick)
part=part.edges('#Z').fillet(fil)
result=part
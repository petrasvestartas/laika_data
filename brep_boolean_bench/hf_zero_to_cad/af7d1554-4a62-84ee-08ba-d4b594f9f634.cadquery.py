import cadquery as cq
h = 35.0
base = cq.Workplane('XY').polyline([(-40,-25),(40,-25),(40,25),(-40,25)]).close()
mid = base.workplane(offset=h).polyline([(-15,-10),(15,-10),(15,10),(-15,10)]).close()
result = mid.loft(combine=True)
result = result.faces('>Z').workplane().hole(5)

import cadquery as cq

base_side = 80.0
top_width = 50.0
top_depth = 70.0
loft_height = 60.0
tri_coords = [(0,0),(base_side,0),(base_side/2,(base_side*(3**0.5))/2)]
bracket_body = (cq.Workplane('XY')
    .polyline(tri_coords)
    .close()
    .workplane(offset=loft_height)
    .rect(top_width, top_depth)
    .loft(combine=True))
result = bracket_body
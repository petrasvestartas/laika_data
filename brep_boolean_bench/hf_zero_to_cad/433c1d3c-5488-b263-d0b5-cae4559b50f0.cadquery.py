import cadquery as cq

triangle_side = 80.0
pipe_length = 100.0
wall_thickness = 2.0
web_thickness = 4.0
web_height_ratio = 0.6
chamfer_distance = 0.5
hole_diameter = 3.0
hole_spacing = 20.0
number_of_holes = 4

triangle_height = (3**0.5/2) * triangle_side
web_height = triangle_height * web_height_ratio

tri_solid = (
    cq.Workplane('XY')
    .polyline([
        (0, 0),
        (triangle_side/2, triangle_height),
        (triangle_side, 0),
    ])
    .close()
    .extrude(pipe_length)
)

hollow = tri_solid.shell(-wall_thickness)

web_plate_width = wall_thickness + web_thickness
web_plate = (
    cq.Workplane('XY')
    .rect(web_plate_width, web_height)
    .center(triangle_side/2, web_height/2)
    .extrude(pipe_length)
)

combined = hollow.union(web_plate)

combined = combined.faces('>X').edges().chamfer(chamfer_distance)

points = [(0, hole_spacing/2 + i*hole_spacing) for i in range(number_of_holes)]
result = (
    combined.faces('>X')
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)

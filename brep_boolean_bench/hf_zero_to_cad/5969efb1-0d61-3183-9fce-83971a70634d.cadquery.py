import cadquery as cq

# Parameters
length = 80.0
outer_width = 30.0
flange_thickness = 6.0
web_height = 40.0
taper_offset = 2.0
hole_diameter = 4.0
hole_spacing = 12.0
hole_count = 4
hole_edge_offset = 8.0
chamfer_distance = 1.0

total_height = flange_thickness * 2 + web_height

# Base extruded block
outer = (
    cq.Workplane("XY")
    .rect(outer_width, total_height)
    .extrude(length)
)

# Inner cavity with variable web thickness (tapered)
inner = (
    cq.Workplane("XY")
    .polyline([
        (-outer_width/2 + flange_thickness, -total_height/2 + flange_thickness),
        ( outer_width/2 - flange_thickness, -total_height/2 + flange_thickness),
        ( outer_width/2 - flange_thickness + taper_offset, -total_height/2 + flange_thickness + web_height/2),
        ( outer_width/2 - flange_thickness, -total_height/2 + flange_thickness + web_height),
        (-outer_width/2 + flange_thickness, -total_height/2 + flange_thickness + web_height),
        (-outer_width/2 + flange_thickness - taper_offset, -total_height/2 + flange_thickness + web_height/2),
    ])
    .close()
    .extrude(length)
)

# Subtract inner cavity to form channel
body = outer.cut(inner)

# Drill hole array on the upper flange face
hole_plane = body.faces(">Y").workplane()
points = [(i * hole_spacing - (hole_spacing * (hole_count - 1) / 2), 0) for i in range(hole_count)]
body_with_holes = hole_plane.pushPoints(points).hole(hole_diameter)

# Apply chamfers on top and bottom edges parallel to Z
result = (
    body_with_holes
    .edges("|Z and >Y")
    .chamfer(chamfer_distance)
    .edges("|Z and <Y")
    .chamfer(chamfer_distance)
)

import cadquery as cq

# Parameters
outer_width = 50.0
outer_height = 50.0
length = 80.0
wall_thickness = 5.0
circle_dia = 30.0
fillet_radius = 5.0
hole_dia = 10.0
hole_spacing = 30.0
rib_thickness = 4.0
rib_height = 15.0

# Base square tube with external fillet
square_outer = cq.Workplane('XY').rect(outer_width, outer_height).extrude(length)
square_outer = square_outer.edges().fillet(fillet_radius)
inner_square = cq.Workplane('XY').rect(outer_width - 2*wall_thickness, outer_height - 2*wall_thickness).extrude(length)
square_tube = square_outer.cut(inner_square)

# Circular channel intersecting the square tube
cyl_center_x = (outer_width/2) - wall_thickness - (circle_dia/2)
circle_extension = (
    cq.Workplane('XY')
    .center(cyl_center_x, 0)
    .circle(circle_dia/2 + wall_thickness)
    .extrude(length)
)
combined_body = square_tube.union(circle_extension)

# Cut the cylindrical void to form the channel
circular_void = (
    cq.Workplane('XY')
    .center(cyl_center_x, 0)
    .circle(circle_dia/2)
    .extrude(length)
)
combined_body = combined_body.cut(circular_void)

# Add through mounting holes on the top face
combined_body = (
    combined_body.faces('>Z')
    .workplane()
    .center(-hole_spacing/2, 0)
    .hole(hole_dia)
    .center(hole_spacing, 0)
    .hole(hole_dia)
)

# Add internal stiffening rib on the square side
rib = (
    cq.Workplane('XY')
    .center(-outer_width/2 + wall_thickness + rib_thickness/2, 0)
    .rect(rib_thickness, rib_height)
    .extrude(length)
)
result = combined_body.union(rib)

import cadquery as cq

# Parameters
body_diameter = 80.0
body_length = 100.0
wall_thickness = 5.0
cavity_diameter = 30.0
guide_hole_diameter = 12.0
rib_height = 6.0
rib_width = 8.0
number_of_ribs = 8
chamfer_size = 1.0

# Outer solid
outer = cq.Workplane('XY').circle(body_diameter/2).extrude(body_length)
# Inner wall cut
inner_wall = cq.Workplane('XY').circle((body_diameter/2 - wall_thickness)).extrude(body_length)
body = outer.cut(inner_wall)
# Central cavity
cavity = cq.Workplane('XY').circle(cavity_diameter/2).extrude(body_length)
body = body.cut(cavity)
# Guide rod through-hole (coincident with axis)
guide_hole = cq.Workplane('XY').circle(guide_hole_diameter/2).extrude(body_length)
body = body.cut(guide_hole)
# Prepare rib prototype
outer_radius = body_diameter/2
rib = (cq.Workplane('XY')
       .box(rib_width, body_length, rib_height, centered=True)
       .translate((outer_radius + rib_height/2, 0, 0)))
# Add ribs via polar pattern
body_with_ribs = body
for i in range(number_of_ribs):
    angle = i * 360.0 / number_of_ribs
    rib_i = rib.rotate((0, 0, 0), (0, 0, 1), angle)
    body_with_ribs = body_with_ribs.union(rib_i)
# Chamfer outer vertical edges
result = body_with_ribs.edges("|Z").chamfer(chamfer_size)
import cadquery as cq

leg_length = 60.0
leg_thickness = 6.0
leg_width = 8.0
leg_angle = 30.0
hole_diameter = 5.0
hole_depth = 4.0
hole_clearance = 5.0
holes_per_leg = 4
hole_spacing = (leg_length - 2 * hole_clearance) / (holes_per_leg - 1)
inner_fillet_radius = 2.0

leg1 = cq.Workplane("XY").box(leg_length, leg_thickness, leg_width).translate((leg_length/2, 0, 0))
leg2 = cq.Workplane("XY").box(leg_length, leg_thickness, leg_width).translate((leg_length/2, 0, 0)).rotate((0,0,0), (0,0,1), leg_angle)
result = leg1.union(leg2)

result = result.edges("|Z").filter(lambda e: abs(e.Center().x) < 1e-3 and abs(e.Center().y) < 1e-3).fillet(inner_fillet_radius)

result = result.faces(">Z").workplane()
result = result.move(-leg_length/2 + hole_clearance, 0).rarray(hole_spacing, 0, holes_per_leg, 1).hole(hole_diameter, hole_depth)

result = result.faces(">Z").workplane().transformed(rotate=(0,0,leg_angle))
result = result.move(-leg_length/2 + hole_clearance, 0).rarray(hole_spacing, 0, holes_per_leg, 1).hole(hole_diameter, hole_depth)

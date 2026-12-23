import cadquery as cq

leg_length = 80.0
leg_width = 15.0
thickness = 8.0
fillet_radius = 2.0
hole_diameter = 4.0
hole_offset = 10.0
hole_count = 4

profile = [
    (0, 0),
    (leg_width, 0),
    (leg_width, thickness),
    (thickness, thickness),
    (thickness, leg_width),
    (0, leg_width),
]

result = cq.Workplane('XY').polyline(profile).close().extrude(leg_length)
result = result.edges().fillet(fillet_radius)

hole_spacing = (leg_length - 2 * hole_offset) / (hole_count - 1)

xp_face = result.faces('>X')
xp_wp = xp_face.workplane()
xp_points = [(hole_offset + i * hole_spacing, 0) for i in range(hole_count)]
result = xp_wp.pushPoints(xp_points).hole(hole_diameter)

yp_face = result.faces('>Y')
yp_wp = yp_face.workplane()
yp_points = [(hole_offset + i * hole_spacing, 0) for i in range(hole_count)]
result = yp_wp.pushPoints(yp_points).hole(hole_diameter)

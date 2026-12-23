import cadquery as cq
import math
outer_radius = 40.0
inner_radius = 30.0
head_thickness = 15.0
rib_extra = 4.0
port_diameter = 8.0
port_spacing_deg = 120.0
outlet_radius = 10.0
outlet_length = 10.0
bevel_distance = 1.0
outer = cq.Workplane('XY').circle(outer_radius).extrude(head_thickness)
inner = cq.Workplane('XY').circle(inner_radius).extrude(head_thickness)
shell = outer.cut(inner)
rib_solid = cq.Workplane('XY').cylinder(head_thickness, inner_radius + rib_extra)
rib = shell.intersect(rib_solid)
body = shell.union(rib)
outlet = cq.Workplane('XY').center(0,0).circle(outlet_radius).extrude(-outlet_length)
body = body.union(outlet)
body = body.faces('<Z').edges().chamfer(bevel_distance)
port_points = []
for i in range(3):
    angle = math.radians(i * port_spacing_deg)
    x = (outer_radius - 2.0) * math.cos(angle)
    y = (outer_radius - 2.0) * math.sin(angle)
    port_points.append((x, y))
body = body.faces('>Z').workplane().pushPoints(port_points).hole(port_diameter)
split_solids = body.split(cq.Plane.YZ)
result = split_solids[0]

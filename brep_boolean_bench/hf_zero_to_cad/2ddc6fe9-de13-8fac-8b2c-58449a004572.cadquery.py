import cadquery as cq
import math

module = 4.0
num_teeth = 12
gear_thickness = 10.0
half_thickness = gear_thickness / 2.0
pressure_angle = math.radians(20)
helix_angle = 30.0
chamfer_size = 0.5
bore_diameter = 6.0
groove_width = 2.0

addendum = module
dedendum = 1.25 * module
pitch_dia = module * num_teeth
pitch_r = pitch_dia / 2.0
outer_r = pitch_r + addendum
root_r = pitch_r - dedendum

points = []
steps = num_teeth * 2
for i in range(steps):
    angle = (2 * math.pi / steps) * i
    r = outer_r if i % 2 == 1 else root_r
    x = r * math.cos(angle)
    y = r * math.sin(angle)
    points.append((x, y))
points.append(points[0])

half_gear_pos = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .twistExtrude(half_thickness, helix_angle)
    .edges()
    .chamfer(chamfer_size)
)

half_gear_neg = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .twistExtrude(half_thickness, -helix_angle)
    .edges()
    .chamfer(chamfer_size)
)

gear_body = half_gear_pos.union(half_gear_neg)
gear_body = gear_body.faces("<Z").workplane().hole(bore_diameter)

groove_radius = bore_diameter / 2.0 + groove_width / 2.0
gear_body = gear_body.faces(">Z").workplane().circle(groove_radius).cutBlind(groove_width)

result = gear_body
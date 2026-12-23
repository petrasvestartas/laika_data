import cadquery as cq
import math

core_radius = 15.0
core_height = 30.0
flared_radius = 40.0
flared_height = 70.0
steps = 5
step_height = (flared_height - core_height) / steps
fillet_radius = 1.5
hole_diameter = 5.0
hole_count = 12
hole_ring_radius = (core_radius + flared_radius) / 2

loft = cq.Workplane('XY').polygon(6, core_radius)
for i in range(1, steps + 1):
    loft = loft.workplane(offset=step_height).polygon(6, core_radius + (flared_radius - core_radius) * (i / steps))
result = loft.loft(combine=True)
result = result.edges().fillet(fillet_radius)

hole_points = []
for i in range(hole_count):
    angle = 2 * math.pi * i / hole_count
    x = hole_ring_radius * math.cos(angle)
    y = hole_ring_radius * math.sin(angle)
    hole_points.append((x, y))

result = (
    result
    .faces('>Z')
    .workplane()
    .pushPoints(hole_points)
    .hole(hole_diameter)
)

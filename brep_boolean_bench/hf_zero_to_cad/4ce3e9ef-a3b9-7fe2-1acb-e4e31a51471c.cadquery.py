import cadquery as cq
import math
inner_radius = 30
wall_thickness = 5
outer_radius = inner_radius + wall_thickness
cover_height = 40
snap_ridge_width = 3
snap_ridge_height = 4
snap_ridge_base = 2
rim_thickness = 3
rim_fillet_radius = 1.5
hole_diameter = 5
hole_count = 4
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(inner_radius, 0)
    .lineTo(inner_radius, cover_height - snap_ridge_height - snap_ridge_base)
    .lineTo(inner_radius + snap_ridge_width, cover_height - snap_ridge_height - snap_ridge_base)
    .lineTo(inner_radius + snap_ridge_width, cover_height - snap_ridge_base)
    .lineTo(inner_radius, cover_height - snap_ridge_base)
    .lineTo(inner_radius, cover_height)
    .lineTo(outer_radius, cover_height)
    .threePointArc((outer_radius, cover_height + rim_thickness), (outer_radius - rim_fillet_radius, cover_height + rim_thickness))
    .lineTo(0, cover_height + rim_thickness)
    .close()
)
result = profile.revolve()
points = []
for i in range(hole_count):
    angle = 2 * math.pi * i / hole_count
    r = outer_radius * 0.7
    points.append((r * math.cos(angle), r * math.sin(angle)))
result = (
    result
    .workplane(offset=cover_height + rim_thickness)
    .pushPoints(points)
    .hole(hole_diameter)
)

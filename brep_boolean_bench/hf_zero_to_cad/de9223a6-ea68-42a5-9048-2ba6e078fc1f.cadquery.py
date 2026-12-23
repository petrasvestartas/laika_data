import cadquery as cq
import math

cap_height = 30.0
outer_radius = 45.0
inner_radius_base = 22.0
inner_radius_top = 18.0
wall_thickness = outer_radius - inner_radius_base
groove_depth = 3.0
groove_width = 5.0
outer_fillet_radius = 2.0
chamfer_size = 1.0
mounting_hole_dia = 4.0
mounting_hole_offset = inner_radius_base + (wall_thickness / 2)
mounting_hole_angles = [0, 90, 180, 270]

profile = (
    cq.Workplane("XY")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, cap_height - outer_fillet_radius)
    .radiusArc((outer_radius - outer_fillet_radius, cap_height), outer_fillet_radius)
    .lineTo(inner_radius_top, cap_height)
    .lineTo(inner_radius_base, 0)
    .close()
)
result = profile.revolve()

groove_cutter = (
    cq.Workplane("XY")
    .center(0, cap_height - groove_width / 2)
    .circle(outer_radius - groove_depth / 2)
    .extrude(groove_width)
)
result = result.cut(groove_cutter)

for angle in mounting_hole_angles:
    x = mounting_hole_offset * math.cos(math.radians(angle))
    y = mounting_hole_offset * math.sin(math.radians(angle))
    hole = (
        cq.Workplane("XY")
        .center(x, y)
        .circle(mounting_hole_dia / 2)
        .extrude(cap_height + 2)
    )
    result = result.cut(hole)

rib_thickness = 2.0
rib_height = cap_height * 0.6
rib = (
    cq.Workplane("XY")
    .moveTo(inner_radius_base, 0)
    .lineTo(inner_radius_base, rib_height)
    .lineTo(inner_radius_base + rib_thickness, rib_height)
    .lineTo(inner_radius_base + rib_thickness, 0)
    .close()
    .revolve()
)
result = result.union(rib)

clearance_depth = 2.0
clearance = (
    cq.Workplane("XY")
    .center(0, cap_height - clearance_depth/2)
    .circle(inner_radius_top - 1.0)
    .extrude(clearance_depth)
)
result = result.cut(clearance)

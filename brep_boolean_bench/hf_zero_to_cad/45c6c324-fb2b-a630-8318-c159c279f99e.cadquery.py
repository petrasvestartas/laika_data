import cadquery as cq
import math

outer_diameter = 80.0
inner_diameter = 20.0
pulley_width = 20.0
rib_height = 5.0
rib_width = 8.0
rib_spacing = 12.0
rib_count = int(360.0 / (rib_width + rib_spacing))
outer_radius = outer_diameter / 2.0
chamfer_size = 0.5
groove_depth = 3.0
groove_width = 4.0

result = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(pulley_width)
)
result = result.faces(">Z").workplane().hole(inner_diameter)

rib_base = (
    cq.Workplane("XY")
    .transformed(offset=cq.Vector(outer_radius - rib_height / 2.0, 0, 0))
    .box(rib_height, rib_width, pulley_width)
)
result = result.union(rib_base)
for i in range(1, rib_count):
    angle = i * 360.0 / rib_count
    rib_copy = rib_base.rotate((0, 0, 0), (0, 0, 1), angle)
    result = result.union(rib_copy)

groove = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .circle(outer_radius - groove_depth)
    .extrude(groove_width)
    .translate((0, 0, pulley_width / 2.0 - groove_width / 2.0))
)
result = result.cut(groove)
result = result.faces(">Z").edges().chamfer(chamfer_size)

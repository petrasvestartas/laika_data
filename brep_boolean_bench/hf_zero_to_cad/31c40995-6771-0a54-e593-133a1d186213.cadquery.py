import cadquery as cq
import math

knob_outer_radius = 30.0
knob_height = 20.0
rib_thickness = 2.0
rib_height = 5.0
rib_width = 2.0
rib_count = 12
overlap = 0.2
central_bore_top_radius = 4.0
central_bore_bottom_radius = 2.0
central_bore_depth = knob_height - 2.0
counterbore_diameter = 6.0
counterbore_depth = 2.0
set_screw_diameter = 2.0
chamfer_size = 0.5

base = cq.Workplane("XY").circle(knob_outer_radius).extrude(knob_height)

rib_base = (
    cq.Workplane("XZ")
    .rect(rib_thickness, rib_height)
    .extrude(rib_width)
    .translate((knob_outer_radius + rib_thickness / 2.0 - overlap, 0.0, knob_height / 2.0))
)

ribs = []
for i in range(rib_count):
    angle = i * 360.0 / rib_count
    ribs.append(rib_base.rotate((0, 0, 0), (0, 0, 1), angle))

knob_with_ribs = base
for rib in ribs:
    knob_with_ribs = knob_with_ribs.union(rib)

# Tapered bore (cone) cut from top
tapered_bore = (
    cq.Workplane("XY")
    .workplane(offset=knob_height)
    .circle(central_bore_top_radius)
    .workplane(offset=-central_bore_depth)
    .circle(central_bore_bottom_radius)
    .loft()
)

counterbore = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(counterbore_diameter / 2.0)
    .extrude(-counterbore_depth)
    .translate((0, 0, knob_height))
)

set_screw_hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(set_screw_diameter / 2.0)
    .extrude(-counterbore_depth)
    .translate((0, 0, knob_height))
)

result = (
    knob_with_ribs
    .cut(tapered_bore)
    .cut(counterbore)
    .cut(set_screw_hole)
    .edges(">Z")
    .chamfer(chamfer_size)
)

import cadquery as cq
import math

knob_outer_radius = 30.0
knob_length = 60.0
shaft_radius = 8.0
shaft_length = 20.0
rib_width = 4.0
rib_height = 5.0
rib_count = 8
set_screw_dia = 4.0
counterbore_dia = 7.0
counterbore_depth = 5.0
hole_offset_from_base = 15.0
fillet_radius = 1.0
chamfer_dist = 0.8

profile = (
    cq.Workplane("XZ")
    .moveTo(shaft_radius, 0)
    .lineTo(shaft_radius, shaft_length)
    .lineTo(knob_outer_radius, shaft_length)
    .threePointArc((knob_outer_radius + 5, shaft_length + 10), (knob_outer_radius, shaft_length + 10))
    .lineTo(0, shaft_length + 10)
    .close()
)
body = profile.revolve(axisStart=(0,0,0), axisEnd=(0,1,0)).tag("body")

ribs = cq.Workplane()
for i in range(rib_count):
    angle = i * 360.0 / rib_count
    rib = (
        cq.Workplane("YZ")
        .center(knob_outer_radius - rib_height/2, 0)
        .rect(rib_width, knob_length)
        .extrude(rib_height)
        .rotate((0,0,0), (0,1,0), angle)
    )
    ribs = ribs.union(rib)
combined = body.union(ribs)
combined = (
    combined.faces(">X")
    .workplane()
    .center(0, shaft_length + hole_offset_from_base)
    .cboreHole(set_screw_dia, counterbore_dia, counterbore_depth)
)
combined = combined.edges("|Z").fillet(fillet_radius)
combined = combined.edges("<<Z").chamfer(chamfer_dist)
result = combined
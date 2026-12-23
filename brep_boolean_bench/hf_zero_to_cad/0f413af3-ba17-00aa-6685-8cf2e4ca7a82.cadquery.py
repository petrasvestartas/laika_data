import cadquery as cq
import math

hub_radius = 20
hub_height = 15
vane_count = 8
vane_length = 30
vane_width = 12
vane_thickness = hub_height
leading_curve_radius = 6
clearance_hole_dia = 4
clearance_hole_offset = 5
chamfer_size = 1
root_extension = 2

hub = cq.Workplane("XY").circle(hub_radius).extrude(hub_height)

blade_profile = (
    cq.Workplane("XY")
    .moveTo(hub_radius - root_extension, -vane_width/2)
    .lineTo(hub_radius + vane_length, -vane_width/2)
    .threePointArc((hub_radius + vane_length + leading_curve_radius, 0), (hub_radius + vane_length, vane_width/2))
    .lineTo(hub_radius - root_extension, vane_width/2)
    .close()
)

blade = blade_profile.extrude(vane_thickness)

hole_cutter = (
    cq.Workplane("XY")
    .center(hub_radius + vane_length - clearance_hole_offset, 0)
    .circle(clearance_hole_dia/2)
    .extrude(vane_thickness*2)
)

blade = blade.cut(hole_cutter)

result = hub
for i in range(vane_count):
    angle = i * 360.0 / vane_count
    rotated = blade.rotate((0, 0, 0), (0, 0, 1), angle)
    result = result.union(rotated)

result = result.edges("|Z").chamfer(chamfer_size)

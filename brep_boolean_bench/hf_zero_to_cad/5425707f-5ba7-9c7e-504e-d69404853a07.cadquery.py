import cadquery as cq
import math
flange_outer_radius = 45
flange_inner_radius = 20
flange_thickness = 10
central_hole_diameter = 8
counterbore_diameter = 15
counterbore_depth = 5
mounting_hole_diameter = 4
mounting_hole_count = 6
mounting_hole_circle_radius = (flange_outer_radius + flange_inner_radius) / 2
knurl_count = 24
knurl_height = 2
knurl_thickness = 1.5
knurl_width = 3
chamfer_size = 0.5
profile = (
    cq.Workplane("XZ")
    .moveTo(flange_inner_radius, 0)
    .lineTo(flange_inner_radius, flange_thickness)
    .lineTo(flange_outer_radius, flange_thickness)
    .lineTo(flange_outer_radius, 0)
    .close()
)
result = profile.revolve()
result = result.faces(">Z").workplane().hole(central_hole_diameter)
result = result.faces(">Z").workplane().center(0, 0).hole(counterbore_diameter, counterbore_depth)
points = [
    (
        mounting_hole_circle_radius * math.cos(i * 2 * math.pi / mounting_hole_count),
        mounting_hole_circle_radius * math.sin(i * 2 * math.pi / mounting_hole_count),
    )
    for i in range(mounting_hole_count)
]
result = result.faces(">Z").workplane().pushPoints(points).hole(mounting_hole_diameter)
for i in range(knurl_count):
    angle = i * 360.0 / knurl_count
    knurl_piece = (
        cq.Workplane("XY")
        .rect(knurl_width, knurl_height)
        .extrude(knurl_thickness)
        .translate((flange_outer_radius + knurl_thickness / 2, 0, 0))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    result = result.union(knurl_piece)
result = result.edges(">Z").chamfer(chamfer_size)

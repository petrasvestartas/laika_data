import cadquery as cq
import math

outer_radius_step1 = 30.0
outer_radius_step2 = 20.0
step_height = 20.0
block_height = 50.0
groove_width = 5.0
groove_height = 5.0
groove_position = step_height / 2.0
counterbore_hole_dia = 8.0
counterbore_dia = 12.0
counterbore_depth = 5.0
hole_count = 4
hole_circle_radius = outer_radius_step2 / 2.0
chamfer_dist = 1.0

profile = (
    cq.Workplane()
    .moveTo(0, 0)
    .lineTo(outer_radius_step1, 0)
    .lineTo(outer_radius_step1, step_height)
    .lineTo(outer_radius_step2, step_height)
    .lineTo(outer_radius_step2, block_height)
    .lineTo(0, block_height)
    .close()
)

solid = profile.revolve(360)

groove = (
    cq.Workplane()
    .center(0, 0)
    .workplane(offset=groove_position)
    .cylinder(groove_height, outer_radius_step1 - groove_width)
)
solid = solid.cut(groove)

positions = [
    (hole_circle_radius * math.cos(2 * math.pi * i / hole_count),
     hole_circle_radius * math.sin(2 * math.pi * i / hole_count))
    for i in range(hole_count)
]

solid = (
    solid.faces(">Z").workplane()
    .pushPoints(positions)
    .hole(counterbore_hole_dia)
    .pushPoints(positions)
    .hole(counterbore_dia, counterbore_depth)
)

solid = solid.edges("|Z").chamfer(chamfer_dist)

result = solid
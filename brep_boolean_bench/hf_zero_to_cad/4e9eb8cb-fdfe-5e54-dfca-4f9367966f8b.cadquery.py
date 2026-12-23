import cadquery as cq

outer_dia = 100.0
thickness = 10.0
boss_dia = 30.0
boss_height = 12.0
hole_dia = 6.0
hole_depth = 8.0
fillet_r = 2.0
hole_radius_offset = (boss_dia/2 + outer_dia/2) / 2

base_plate = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .extrude(thickness)
)

boss = (
    cq.Workplane('XY')
    .circle(boss_dia/2)
    .extrude(boss_height)
    .translate((0, 0, thickness))
)

flange = base_plate.union(boss)

filleted = flange.fillet(fillet_r)

hole_positions = [
    (hole_radius_offset, 0),
    (-hole_radius_offset, 0),
    (0, hole_radius_offset),
    (0, -hole_radius_offset)
]

final = filleted
for x, y in hole_positions:
    hole_cylinder = (
        cq.Workplane('XY')
        .center(x, y)
        .workplane(offset=thickness - hole_depth)
        .circle(hole_dia/2)
        .extrude(hole_depth)
    )
    final = final.cut(hole_cylinder)

result = final
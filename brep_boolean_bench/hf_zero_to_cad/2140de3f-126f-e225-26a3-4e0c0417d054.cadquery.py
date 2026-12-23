import cadquery as cq

cover_width = 80.0
cover_height = 20.0
wall_thickness = 5.0
boss_diameter = 30.0
boss_height = 10.0
hole_diameter = 5.0
chamfer_dist = 1.0

base = (
    cq.Workplane("XY")
    .polyline([
        (-cover_width / 2, 0),
        (cover_width / 2, 0),
        (cover_width / 2, cover_height)
    ])
    .threePointArc((0, cover_height + cover_width / 2), (-cover_width / 2, cover_height))
    .close()
    .extrude(wall_thickness)
)

boss = (
    cq.Workplane("XY")
    .workplane(offset=wall_thickness)
    .center(0, 0)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
)

part = base.union(boss)

hole_cyl = (
    cq.Workplane("XY")
    .workplane(offset=wall_thickness)
    .center(0, 0)
    .circle(hole_diameter / 2)
    .extrude(boss_height + wall_thickness)
)

part = part.cut(hole_cyl)

part = part.edges("|Z").chamfer(chamfer_dist)

split_plane = cq.Plane.YZ
result = part.split(split_plane)

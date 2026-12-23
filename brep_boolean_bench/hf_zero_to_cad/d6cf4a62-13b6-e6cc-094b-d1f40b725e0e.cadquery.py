import cadquery as cq

outer_diameter = 80.0
inner_diameter = 30.0
thickness = 10.0
boss_diameter = 20.0
boss_height = 6.0
hole_diameter = 8.0
chamfer_distance = 1.0
rib_height = 2.0
rib_width = 5.0
rib_count = 6
rib_radius = inner_diameter / 2 + rib_width / 2

base = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(thickness)
)

boss = (
    cq.Workplane("XY")
    .circle(boss_diameter / 2)
    .extrude(boss_height)
    .translate((0, 0, thickness - boss_height))
)

rib = (
    cq.Workplane("XY")
    .rect(rib_width, rib_height)
    .extrude(thickness)
    .translate((rib_radius, 0, 0))
)

ribs = rib
for i in range(1, rib_count):
    ribs = ribs.union(rib.rotate((0, 0, 0), (0, 0, 1), i * 360 / rib_count))

combined = base.union(boss).union(ribs)

pre_chamfer = combined.faces(">Z").edges().chamfer(chamfer_distance)

hole = (
    cq.Workplane("XY")
    .circle(hole_diameter / 2)
    .extrude(thickness + 2)
    .translate((outer_diameter / 2 - hole_diameter / 2, 0, -1))
)

hole_pattern = hole
for i in range(1, 6):
    hole_pattern = hole_pattern.union(hole.rotate((0, 0, 0), (0, 0, 1), i * 60))

result = pre_chamfer.cut(hole_pattern)

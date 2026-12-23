import cadquery as cq
import math

outer_diameter = 80.0
plate_thickness = 8.0
raised_annulus_outer_radius = 20.0
raised_annulus_inner_radius = 12.0
raised_annulus_height = 4.0
hole_diameter = 6.0
hole_offset1 = (30.0, 0.0)
hole_offset2 = (0.0, 30.0)
slot_width = 8.0
slot_height = 4.0
rib_width = 6.0
rib_height = 3.0
rib_count = 8

base_sketch = (
    cq.Sketch()
    .circle(outer_diameter / 2)
    .rect(slot_width, slot_height, mode="a")
)

base_plate = (
    cq.Workplane("XY")
    .placeSketch(base_sketch)
    .extrude(plate_thickness)
)

annulus_sketch = (
    cq.Sketch()
    .circle(raised_annulus_outer_radius)
    .circle(raised_annulus_inner_radius, mode="s")
)

raised_annulus = (
    cq.Workplane("XY")
    .placeSketch(annulus_sketch)
    .extrude(raised_annulus_height)
)

combined = base_plate.union(raised_annulus)

through_hole = (
    cq.Workplane("XY")
    .circle(hole_diameter / 2)
    .extrude(plate_thickness + raised_annulus_height + 2)
)

hole1 = through_hole.translate((hole_offset1[0], hole_offset1[1], -1))
hole2 = through_hole.translate((hole_offset2[0], hole_offset2[1], -1))

with_holes = combined.cut(hole1).cut(hole2)

ribs = cq.Workplane("XY")
for i in range(rib_count):
    angle = math.radians(i * 360.0 / rib_count)
    x = (outer_diameter / 2 - rib_width) * math.cos(angle)
    y = (outer_diameter / 2 - rib_width) * math.sin(angle)
    rib = (
        cq.Workplane("XY")
        .center(x, y)
        .rect(rib_width, rib_height)
        .extrude(rib_height)
    )
    ribs = ribs.union(rib)

with_ribs = with_holes.union(ribs)

result = with_ribs
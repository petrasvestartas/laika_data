import cadquery as cq

outer_diameter = 80.0
outer_radius = outer_diameter / 2.0
plate_thickness = 8.0
boss_diameter = 30.0
boss_radius = boss_diameter / 2.0
blind_hole_diameter = 12.0
blind_hole_depth = 6.0
insert_diameter = 6.0
num_inserts = 8
insert_radius = outer_radius - 10.0
rib_width = 5.0
rib_depth = 2.0

sketch = (
    cq.Sketch()
    .circle(outer_radius)
    .circle(boss_radius)
)

base = (
    cq.Workplane("XY")
    .placeSketch(sketch)
    .extrude(plate_thickness)
)

rib_center_offset = boss_radius + (outer_radius - boss_radius) / 2.0
rib_length = outer_radius - boss_radius

rib0 = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .center(0, rib_center_offset)
    .rect(rib_width, rib_length)
    .extrude(-rib_depth)
)

rib90 = rib0.rotate((0, 0, 0), (0, 0, 1), 90)
rib180 = rib0.rotate((0, 0, 0), (0, 0, 1), 180)
rib270 = rib0.rotate((0, 0, 0), (0, 0, 1), 270)

ribs = rib0.union(rib90).union(rib180).union(rib270)

result = (
    base
    .union(ribs)
    .faces(">Z")
    .workplane()
    .hole(blind_hole_diameter, blind_hole_depth)
    .faces(">Z")
    .workplane()
    .rarray(insert_radius, insert_radius, num_inserts, 1)
    .hole(insert_diameter, plate_thickness)
)

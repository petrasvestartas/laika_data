import cadquery as cq
import math

plate_length = 80.0
plate_width = 50.0
plate_thickness = 5.0
fillet_radius = 3.0
chamfer_size = 0.8
hole_diameter = 5.5
hole_pattern_radius = 25.0
tab_length = 20.0
tab_width = 10.0
boss_radius = 12.0
boss_height = 4.0
rib_thickness = 2.0
rib_height = 4.0
head_diameter = 8.5
head_depth = 2.0
small_fillet = 0.5

base_sketch = (
    cq.Sketch()
    .rect(plate_length, plate_width)
    .push([(0, plate_width / 2 + tab_width / 2)])
    .rect(tab_length, tab_width)
)

result = (
    cq.Workplane("XY")
    .add(base_sketch)
    .extrude(plate_thickness)
    .edges("|Z")
    .fillet(fillet_radius)
    .edges(">Z")
    .chamfer(chamfer_size)
)

hole_positions = [
    (
        hole_pattern_radius * math.cos(2 * math.pi * i / 6),
        hole_pattern_radius * math.sin(2 * math.pi * i / 6),
    )
    for i in range(6)
]
result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

result = (
    result
    .faces("<Z")
    .workplane()
    .circle(boss_radius)
    .extrude(boss_height)
)

for angle in [0, 90, 180, 270]:
    result = (
        result
        .faces("<Z")
        .workplane()
        .transformed(offset=(0, 0, -rib_height), rotate=(0, 0, angle))
        .rect(plate_length - 2 * fillet_radius, rib_thickness)
        .extrude(rib_height)
    )

result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .cskHole(head_diameter, hole_diameter, head_depth)
)

result = (
    result
    .faces(">Z")
    .edges()
    .fillet(small_fillet)
)

import cadquery as cq
import math

# Parameters
base_length = 80.0
base_width = 60.0
base_thickness = 8.0
flange_width = 12.0
fillet_radius = 2.0
hole_diameter = 5.0
hole_spacing_x = 20.0
hole_spacing_y = 20.0
hole_rows = 3
hole_cols = 4
rib_width = 5.0
rib_height = 2.0
boss_radius = 10.0

# Derived dimensions
outer_length = base_length + 2 * flange_width
outer_width = base_width + 2 * flange_width
hole_offset_x = -base_length/2 + (base_length - (hole_cols - 1) * hole_spacing_x) / 2
hole_offset_y = -base_width/2 + (base_width - (hole_rows - 1) * hole_spacing_y) / 2

# Composite sketch: outer rectangle with central circular boss (additive)
outer_sketch = (
    cq.Sketch()
    .rect(outer_length, outer_width)
    .circle(boss_radius)
)

# Base extrusion with fillet
result = cq.Workplane("XY").placeSketch(outer_sketch).extrude(base_thickness)
result = result.edges().fillet(fillet_radius)

# Underside ribs (extrude downwards from bottom face)
rib_profile = (
    cq.Sketch()
    .rect(rib_width, base_length)
    .rect(base_width, rib_width)
)

ribs = (
    result
    .faces("<Z")
    .workplane()
    .placeSketch(rib_profile)
    .extrude(-rib_height)
)
result = result.union(ribs)

# Drill patterned through holes on top face within base area
points = []
for i in range(hole_cols):
    for j in range(hole_rows):
        x = hole_offset_x + i * hole_spacing_x
        y = hole_offset_y + j * hole_spacing_y
        points.append((x, y))

result = (
    result
    .faces(">Z")
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)

# Chamfer top outer perimeter edges for safety
result = result.faces(">Z").edges().chamfer(0.5)

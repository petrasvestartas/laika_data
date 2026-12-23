import cadquery as cq

# Parameters
arm_length = 80.0
arm_width_max = 30.0
arm_thickness = 10.0
notch_depth = 15.0
pin_hole_dia = 8.0
fillet_radius = 3.0
oil_hole_dia = 4.0
oil_hole_spacing = 12.0
oil_hole_rows = 3
oil_hole_cols = 4
oil_hole_offset_x = 0.25 * arm_length
oil_hole_offset_y = 0.2 * arm_width_max

# Base profile sketch for rocker arm (non‑trivial closed shape)
sketch = cq.Sketch()\
    .polygon([ (0,0), (arm_length,0), (arm_length - notch_depth, arm_width_max/2), (arm_length, arm_width_max), (0, arm_width_max) ])

# Extrude to create solid
result = cq.Workplane('XY')\
    .add(sketch)\
    .extrude(arm_thickness)

# Pin hole on pivot side (centered vertically)
result = result.faces("<X").workplane().hole(pin_hole_dia)

# Fillet vertical edges (including pivot side)
result = result.edges("|Z").fillet(fillet_radius)

# Pattern of oil holes on top surface
top_plane = result.faces('>Z').workplane()
points = []
for i in range(oil_hole_cols):
    for j in range(oil_hole_rows):
        x = oil_hole_offset_x + i * oil_hole_spacing
        y = oil_hole_offset_y + j * oil_hole_spacing
        if 0 < x < arm_length and 0 < y < arm_width_max:
            points.append((x, y))
result = top_plane.pushPoints(points).hole(oil_hole_dia)

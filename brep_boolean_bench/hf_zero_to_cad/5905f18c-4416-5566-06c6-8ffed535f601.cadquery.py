import cadquery as cq
from math import pi, cos, sin

gear_height = 60.0
base_radius = 40.0
top_radius = 20.0
num_teeth = 20
tooth_radial_depth = 4.0
tooth_width = 3.0
bearing_pocket_radius = 15.0
bearing_pocket_depth = 10.0
bearing_hole_diameter = 4.0
bearing_hole_count = 6
chamfer_dist = 1.0

cone_solid = cq.Solid.makeCone(base_radius, top_radius, gear_height)

# Base cone with chamfer on its outer edges
result = (
    cq.Workplane()
    .add(cone_solid)
    .edges()
    .chamfer(chamfer_dist)
)

# Tooth solid (additive)
tooth_solid = (
    cq.Workplane("XY")
    .center(base_radius - tooth_radial_depth/2, 0)
    .rect(tooth_width, gear_height)
    .extrude(tooth_radial_depth)
)

# Add teeth around Z axis
for i in range(num_teeth):
    angle = i * 360.0 / num_teeth
    rotated_tooth = tooth_solid.rotate((0,0,0), (0,0,1), angle)
    result = result.union(rotated_tooth)

# Thrust bearing pocket cut on base face
bearing_pocket = (
    cq.Workplane("XY")
    .circle(bearing_pocket_radius)
    .extrude(-bearing_pocket_depth)
)
result = result.cut(bearing_pocket)

# Pattern holes in pocket
hole = (
    cq.Workplane("XY")
    .circle(bearing_hole_diameter/2)
    .extrude(-bearing_pocket_depth*1.5)
)
for i in range(bearing_hole_count):
    angle = i * 360.0 / bearing_hole_count
    rotated_hole = hole.rotate((0,0,0), (0,0,1), angle).translate((bearing_pocket_radius/2, 0, 0))
    result = result.cut(rotated_hole)

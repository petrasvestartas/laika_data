import cadquery as cq
import math

# Parameters
outer_diameter = 80.0
inner_diameter = 70.0
channel_length = 50.0
wall_thickness = (outer_diameter - inner_diameter) / 2.0
fillet_radius = 2.0
hole_diameter = 4.0
hole_count = 12
hole_depth_factor = 0.9
hole_exclusion_angle = 20.0

# Derived values
outer_radius = outer_diameter / 2.0
inner_radius = inner_diameter / 2.0
mid_z = channel_length / 2.0
radial_hole_center = outer_radius - (wall_thickness * hole_depth_factor) / 2.0
hole_length = wall_thickness * hole_depth_factor

# Base thin-walled cylinder
outer_cyl = cq.Workplane("XY").cylinder(channel_length, outer_radius)
inner_cyl = cq.Workplane("XY").cylinder(channel_length + 2 * wall_thickness, inner_radius)
thin_wall = outer_cyl.cut(inner_cyl)

# Fillet outer rim on top face
thin_wall = thin_wall.faces(">Z").edges().fillet(fillet_radius)

# Blind radial holes pattern
base_hole = (
    cq.Workplane("XZ")
    .cylinder(hole_length, hole_diameter / 2.0)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
result = thin_wall
for i in range(hole_count):
    angle = i * 360.0 / hole_count
    if angle < hole_exclusion_angle or angle > 360.0 - hole_exclusion_angle:
        continue
    rad = math.radians(angle)
    x = radial_hole_center * math.cos(rad)
    y = radial_hole_center * math.sin(rad)
    hole = base_hole.translate((x, y, mid_z))
    result = result.cut(hole)

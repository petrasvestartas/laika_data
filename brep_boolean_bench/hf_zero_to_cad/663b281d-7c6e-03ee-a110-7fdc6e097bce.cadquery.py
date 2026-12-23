import cadquery as cq
import math

# Parameters
torus_center_radius = 30.0  # distance from Z axis to center of octagonal cross-section
cross_section_radius = 8.0   # radius of the octagon's circumcircle
wall_thickness = 2.0
outer_total_radius = torus_center_radius + cross_section_radius
hole_diameter = 5.0
hole_radius = hole_diameter / 2.0
hole_depth = wall_thickness - 0.3
num_holes = 5
chamfer_distance = 0.5

# Generate octagon profile points in XZ plane, offset by torus_center_radius
oct_points = []
for i in range(8):
    angle = math.radians(i * 45)
    x = torus_center_radius + cross_section_radius * math.cos(angle)
    z = cross_section_radius * math.sin(angle)
    oct_points.append((x, z))

# Build revolved octagonal torus
profile = (
    cq.Workplane("XZ")
    .polyline(oct_points)
    .close()
)
solid = (
    profile
    .revolve(360)
    .shell(-wall_thickness)
    .chamfer(chamfer_distance)
)

# Create blind holes
holes = cq.Workplane("XY")
base_cyl = cq.Workplane("YZ").circle(hole_radius).extrude(hole_depth)
hole_center_x = outer_total_radius - hole_depth / 2.0
start_angle = -90.0
spacing_angle = 180.0 / (num_holes + 1)
for i in range(1, num_holes + 1):
    angle = start_angle + i * spacing_angle
    hole = (
        base_cyl
        .translate((hole_center_x, 0, 0))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    holes = holes.union(hole)

result = solid.cut(holes)

import cadquery as cq

flange_radius = 20.0
flange_thickness = 5.0
bellows_outer_radius = 45.0
convolution_height = 3.0
num_convolutions = 6
wall_thickness = 2.0
bore_diameter = 8.0
mount_hole_diameter = 5.0
mount_hole_distance_factor = 0.7
central_boss_diameter = 10.0
central_boss_height = 4.0
chamfer_size = 0.5

points = []
points.append((flange_radius, 0))
points.append((flange_radius, flange_thickness))
for i in range(num_convolutions):
    outer_y = flange_thickness + (2 * i + 1) * convolution_height
    inner_y = flange_thickness + (2 * i + 2) * convolution_height
    points.append((bellows_outer_radius, outer_y))
    points.append((flange_radius, inner_y))

total_height = flange_thickness + 2 * num_convolutions * convolution_height
points.append((0, total_height))
points.append((0, 0))

# Create revolved solid and thin-walled bellows
solid = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .revolve()
    .shell(-wall_thickness)
    .hole(bore_diameter)
    .faces('>Z')
    .workplane()
    .pushPoints([
        (mount_hole_distance_factor * flange_radius, 0),
        (0, mount_hole_distance_factor * flange_radius),
        (-mount_hole_distance_factor * flange_radius, 0),
        (0, -mount_hole_distance_factor * flange_radius),
    ])
    .hole(mount_hole_diameter)
)

# Add central boss on the bottom side
boss = (
    cq.Workplane("XY")
    .circle(central_boss_diameter / 2)
    .extrude(central_boss_height)
    .translate((0, 0, -central_boss_height))
)

result = solid.union(boss).edges('|Z').chamfer(chamfer_size)

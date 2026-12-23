import cadquery as cq

max_diameter = 60.0
min_diameter = 30.0
bellows_length = 70.0
bellows_count = 4
bellows_amplitude = 10.0
wall_thickness = 4.0
outlet_length = 20.0
thread_major_dia = 14.0
groove_depth = 2.0
groove_position = bellows_length * 0.6
chamfer_size = 0.8

start_outer_radius = max_diameter / 2.0 + wall_thickness
end_outer_radius = min_diameter / 2.0 + wall_thickness
start_inner_radius = max_diameter / 2.0

step = bellows_length / (bellows_count * 2)
points = [(start_outer_radius, 0.0)]
for i in range(1, bellows_count * 2 + 1):
    z = i * step
    base_radius = start_outer_radius - (start_outer_radius - end_outer_radius) * (z / bellows_length)
    radius = base_radius + (bellows_amplitude if i % 2 == 0 else -bellows_amplitude)
    points.append((radius, z))
points.append((end_outer_radius, bellows_length))
points.append((end_outer_radius, bellows_length + outlet_length))
points.append((0.0, bellows_length + outlet_length))
points.append((0.0, 0.0))

result = (
    cq.Workplane("XZ")
    .polyline(points)
    .close()
    .revolve()
    .shell(-wall_thickness)
)

result = (
    result.faces(">Z")
    .workplane(offset=groove_position)
    .circle(start_inner_radius - groove_depth)
    .cutBlind(wall_thickness + 0.2)
)

result = (
    result.faces(">Z")
    .workplane(offset=bellows_length + outlet_length / 2.0)
    .circle(thread_major_dia / 2.0)
    .cutBlind(-outlet_length)
)

result = result.faces(">Z").edges().chamfer(chamfer_size)
result = result.faces("<Z").edges().chamfer(chamfer_size)

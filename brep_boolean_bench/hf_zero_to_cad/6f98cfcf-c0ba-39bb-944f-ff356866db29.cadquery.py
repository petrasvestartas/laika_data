import cadquery as cq

inner_radius = 20.0
wall_thickness = 5.0
amplitude = 3.0
bellows_height = 30.0
num_convolutions = 6
lip_total_thickness = 4.0
lip_height = 3.0
fillet_radius = 1.0
chamfer_size = 0.5
passage_diameter = 6.0

outer_base_radius = inner_radius + wall_thickness
outer_peak_radius = outer_base_radius + amplitude
half_period = bellows_height / (num_convolutions * 2)

outer_points = []
for i in range(num_convolutions * 2 + 1):
    z = bellows_height - i * half_period
    radius = outer_peak_radius if i % 2 == 0 else outer_base_radius
    outer_points.append((radius, z))

profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(inner_radius, bellows_height)
    .lineTo(outer_peak_radius, bellows_height)
    .spline(outer_points[1:], includeCurrent=True)
    .close()
)

bellows = profile.revolve()

lip_inner_radius = outer_peak_radius - lip_total_thickness / 2.0
lip_outer_radius = outer_peak_radius + lip_total_thickness / 2.0

lip = (
    cq.Workplane("XY")
    .workplane(offset=bellows_height - 0.01)
    .circle(lip_outer_radius)
    .circle(lip_inner_radius)
    .extrude(lip_height + 0.02)
)

part = bellows.union(lip)

part = part.edges(">Z").fillet(fillet_radius)
part = part.edges("<Z").chamfer(chamfer_size)
part = part.hole(passage_diameter)

result = part
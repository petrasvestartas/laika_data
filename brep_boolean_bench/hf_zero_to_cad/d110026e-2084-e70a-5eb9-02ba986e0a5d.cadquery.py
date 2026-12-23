import cadquery as cq

pipe_diameter = 20.0
wall_thickness = 4.0
bellows_height = 40.0
wave_count = 3
wave_amplitude = 8.0
chamfer_length = 5.0
exit_length = 8.0
base_thickness = wall_thickness
inner_radius = pipe_diameter / 2.0
outer_base_radius = inner_radius + wall_thickness
outer_peak_radius = outer_base_radius + wave_amplitude
wave_length = bellows_height / wave_count

wp = cq.Workplane("XZ")
wp = wp.moveTo(outer_base_radius, 0).lineTo(outer_base_radius, base_thickness)

for i in range(wave_count):
    start_y = base_thickness + i * wave_length
    mid_y = start_y + wave_length / 2.0
    end_y = start_y + wave_length
    wp = wp.threePointArc((outer_peak_radius, mid_y), (outer_base_radius, end_y))

top_of_waves_y = base_thickness + wave_count * wave_length
top_y = top_of_waves_y + exit_length
mid_chamfer_y = top_of_waves_y + exit_length - chamfer_length
wp = (
    wp.lineTo(outer_base_radius, mid_chamfer_y)
    .lineTo(outer_base_radius - chamfer_length, top_y)
    .lineTo(inner_radius, top_y)
    .lineTo(inner_radius, 0)
    .close()
)

result = wp.revolve()

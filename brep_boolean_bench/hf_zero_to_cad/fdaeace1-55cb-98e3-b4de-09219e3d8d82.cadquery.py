import cadquery as cq
outer_diameter = 60
outer_radius = outer_diameter/2.0
housing_height = 80
shoulder_height = 20
inner_diameter = 30
inner_radius = inner_diameter/2.0
thread_diameter = 32
thread_radius = thread_diameter/2.0
thread_length = 30
spring_seat_depth = 10
profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, housing_height - shoulder_height)
    .lineTo(outer_radius, housing_height)
    .lineTo(inner_radius, housing_height)
    .lineTo(inner_radius, housing_height - thread_length)
    .lineTo(thread_radius, housing_height - thread_length)
    .lineTo(thread_radius, housing_height - thread_length - spring_seat_depth)
    .lineTo(0, housing_height - thread_length - spring_seat_depth)
    .close()
)
result = profile.revolve()
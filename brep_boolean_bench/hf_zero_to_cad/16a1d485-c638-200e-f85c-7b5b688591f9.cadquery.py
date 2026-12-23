import cadquery as cq
outer_diameter = 60
outer_radius = outer_diameter/2
inner_diameter_main = 30
inner_radius_main = inner_diameter_main/2
step_diameter = 20
step_radius = step_diameter/2
sleeve_length = 80
step_length = 30
fillet_radius = 2
chamfer_size = 1
thread_pitch = 2
thread_length = 15
thread_major_diameter = step_diameter
thread_minor_diameter = step_diameter - 2*thread_pitch
mount_hole_dia = 5
rib_thickness = 2
rib_height = 10
rib_spacing = 20
profile = (
    cq.Workplane('XZ')
    .moveTo(inner_radius_main, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, sleeve_length)
    .lineTo(step_radius, sleeve_length)
    .lineTo(step_radius, sleeve_length - step_length)
    .lineTo(inner_radius_main, sleeve_length - step_length)
    .lineTo(inner_radius_main, 0)
    .close()
)
sleeve = profile.revolve()
sleeve = sleeve.edges('>Z').fillet(fillet_radius)
sleeve = sleeve.faces('<<Z').edges().chamfer(chamfer_size)
hole_cyl = cq.Workplane('XZ').circle(mount_hole_dia/2).extrude(outer_diameter)
for zpos in [sleeve_length/4, 3*sleeve_length/4]:
    sleeve = sleeve.cut(hole_cyl.translate((outer_radius-5, 0, zpos)))
rib = (
    cq.Workplane('YZ')
    .rect(rib_thickness, inner_radius_main*2 - 2*fillet_radius)
    .extrude(rib_height)
    .translate((outer_radius - rib_thickness/2, 0, 0))
)
num_ribs = int((sleeve_length - step_length) / rib_spacing)
for i in range(num_ribs):
    zpos = i * rib_spacing + rib_spacing/2
    sleeve = sleeve.union(rib.translate((0, 0, zpos)))
thread_profile = (
    cq.Workplane('XY')
    .polyline([
        (0, 0),
        (thread_major_diameter/2 - thread_minor_diameter/2, 0),
        (0, thread_pitch/2)
    ])
    .close()
)
valley = thread_profile.twistExtrude(thread_length, 360*thread_length/thread_pitch)
base_thread_cyl = cq.Workplane('XY').circle(thread_major_diameter/2).extrude(thread_length)
threaded_cyl = base_thread_cyl.cut(valley)
threaded_hole = threaded_cyl.translate((0, 0, -thread_length))
sleeve = sleeve.cut(threaded_hole)
result = sleeve

import cadquery as cq, math
# parameters
total_length = 80.0
base_width = 30.0
base_thickness = 8.0
reduced_width = 15.0
reduced_thickness = 4.0
pivot_hole_dia = 6.0
thread_hole_major = 8.0
thread_hole_minor = 6.5
thread_pitch = 2.0
thread_length = 30.0
thread_depth = 0.8
chamfer_size = 0.5
# compute taper angle in degrees for uniform scaling
# taper reduces dimensions linearly, use average of width and thickness reduction
avg_initial = (base_width + base_thickness)/2
avg_final = (reduced_width + reduced_thickness)/2
taper_angle = math.degrees(math.atan((avg_initial - avg_final)/(total_length)))
# main body with taper
body = (
    cq.Workplane('XY')
    .rect(base_width, base_thickness)
    .extrude(total_length, taper=-taper_angle)
)
# pivot hole near base, 10 units from start, centered through thickness
pivot_hole = (
    body.faces('>Z')
    .workplane(offset=10)
    .center(0,0)
    .hole(pivot_hole_dia)
)
# threaded hole positioned 30 units from base, offset 10 units from side
thread_center_x = base_width/2 - 10
thread_center_y = 0
threaded = (
    pivot_hole
    .faces('>Z')
    .workplane(offset=30)
    .center(thread_center_x, thread_center_y)
    .hole(thread_hole_major, depth=total_length-30)
)
# add internal thread cut using helix sweep
# create triangular thread profile
profile = (
    cq.Workplane('XZ')
    .polyline([ (0,0), (thread_pitch/2, thread_depth), (thread_pitch,0) ])
    .close()
)
# create helix wire
helix = cq.Wire.makeHelix(pitch=thread_pitch, height=thread_length, radius=thread_hole_minor/2)
thread_cut = profile.sweep(helix, multisection=True)
# cut thread from body
result = (
    threaded
    .cut(thread_cut)
    .edges('|Z').chamfer(chamfer_size)
)

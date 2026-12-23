import cadquery as cq
BS = cq.selectors.BoxSelector
overall_dia = 40
overall_h = 70
shoulder_h = 30
thread_section_h = 30
thread_dia = 30
insert_len = 20
insert_dia = 20
vent_hole_dia = 5
vent_rows = 3
vent_cols = 6
vent_offset = 2
chamfer_dist = 1
overall_rad = overall_dia/2
thread_rad = thread_dia/2
total_h = shoulder_h + thread_section_h
plug_body = (
    cq.Workplane('XZ')
    .moveTo(0,0)
    .lineTo(overall_rad,0)
    .lineTo(overall_rad, shoulder_h)
    .lineTo(thread_rad, shoulder_h)
    .lineTo(thread_rad, total_h)
    .lineTo(0,total_h)
    .close()
    .revolve()
    .edges()
    .chamfer(chamfer_dist)
)
insert = (
    cq.Workplane('XY')
    .circle(insert_dia/2)
    .extrude(insert_len)
    .translate((0,0,shoulder_h))
)
plug = plug_body.union(insert)
import math
for i in range(vent_rows):
    z_pos = shoulder_h/ (vent_rows+1) * (i+1)
    points = []
    radius = overall_rad - vent_offset
    for j in range(vent_cols):
        angle = 2*math.pi*j/vent_cols
        points.append((radius*math.cos(angle), radius*math.sin(angle)))
    plug = (
        plug.workplane(offset=z_pos)
        .transformed(rotate=(0,90,0))
        .pushPoints(points)
        .hole(vent_hole_dia)
    )
result = plug
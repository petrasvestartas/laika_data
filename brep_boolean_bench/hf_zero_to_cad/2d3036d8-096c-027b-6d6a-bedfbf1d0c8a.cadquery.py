import cadquery as cq

outer_radius_base = 30
outer_radius_step = 20
total_height = 40
step_height = 10
bearing_seat_radius = 12
bearing_seat_depth = 8
pilot_hole_diameter = 5
set_screw_diameter = 4
set_screw_head_diameter = 8
set_screw_head_depth = 3
chamfer_distance = 1
seat_offset = step_height + 2

profile = (cq.Workplane('XZ')
    .moveTo(0, 0)
    .lineTo(outer_radius_base, 0)
    .lineTo(outer_radius_base, step_height)
    .lineTo(outer_radius_step, step_height)
    .lineTo(outer_radius_step, seat_offset)
    .lineTo(outer_radius_base, seat_offset)
    .lineTo(outer_radius_base, total_height - bearing_seat_depth)
    .lineTo(outer_radius_step, total_height - bearing_seat_depth)
    .lineTo(outer_radius_step, total_height)
    .lineTo(0, total_height)
    .close()
    .revolve())

bearing_seat = (cq.Workplane('XY')
    .center(0, 0)
    .circle(bearing_seat_radius)
    .extrude(bearing_seat_depth)
    .translate((0, 0, seat_offset)))

pilot_hole = (cq.Workplane('XY')
    .circle(pilot_hole_diameter/2)
    .extrude(total_height + 2))

set_screw_head = (cq.Workplane('XY')
    .center(0, 0)
    .circle(set_screw_head_diameter/2)
    .extrude(set_screw_head_depth)
    .faces('>Z')
    .edges()
    .chamfer(chamfer_distance))
set_screw = (set_screw_head
    .faces('>Z')
    .workplane()
    .hole(set_screw_diameter)
    .translate((0, 0, total_height - set_screw_head_depth)))

result = profile.cut(bearing_seat).cut(pilot_hole).cut(set_screw)
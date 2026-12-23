import cadquery as cq

outer_dia = 40.0
body_len = 60.0
wall_thk = 2.0
cavity_len = body_len - 2*wall_thk
cavity_dia = outer_dia - 2*wall_thk - 4.0
fillet_radius = 2.0
mount_hole_dia = 5.0
hole_pitch = outer_dia/2 - wall_thk - mount_hole_dia/2
port_width = 15.0
port_height = 10.0
port_depth = wall_thk + 1.0
slot_width = 4.0
slot_angle_increment = 120.0
knurl_dia = 2.0
knurl_spacing = 6.0

result = cq.Workplane("XY").circle(outer_dia/2).extrude(body_len)

cavity = cq.Workplane("XY", origin=(0, 0, wall_thk)).circle(cavity_dia/2).extrude(cavity_len)
result = result.cut(cavity)

result = result.faces(">Z").edges().fillet(fillet_radius)

result = (result
          .faces(">Z")
          .workplane()
          .polarArray(radius=hole_pitch, startAngle=0, angle=360, count=4)
          .hole(mount_hole_dia))

result = (result
          .faces("<Z")
          .workplane()
          .center(0, body_len/4)
          .rect(port_width, port_height)
          .cutBlind(port_depth))

for i in range(3):
    angle = i * slot_angle_increment
    slot = (cq.Workplane("XY")
            .rect(slot_width, body_len)
            .extrude(outer_dia)
            .rotate((0, 0, 0), (0, 0, 1), angle))
    result = result.cut(slot)

knurl_radius = outer_dia/2 - wall_thk/2
num_knurls = int((2*3.14159*knurl_radius) // knurl_spacing)
for i in range(num_knurls):
    angle = i * 360.0 / num_knurls
    knurl = (cq.Workplane("XY")
             .circle(knurl_dia/2)
             .extrude(wall_thk + 0.5)
             .rotate((0, 0, 0), (0, 0, 1), angle)
             .translate((knurl_radius, 0, body_len/2)))
    result = result.cut(knurl)
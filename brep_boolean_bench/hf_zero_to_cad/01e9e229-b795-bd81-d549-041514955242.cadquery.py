import cadquery as cq

knob_outer_radius = 30.0
knob_total_height = 25.0
flange_height = 5.0
flange_outer_radius = 35.0
shaft_radius = 8.0
shaft_height = 12.0
thumb_pad_radius = 15.0
thumb_pad_depth = 4.0
mount_hole_radius = 2.0
mount_hole_distance = 22.0
mount_hole_count = 4
chamfer_distance = 1.0

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, flange_height)
    .lineTo(flange_outer_radius, flange_height)
    .lineTo(flange_outer_radius, knob_total_height - shaft_height)
    .threePointArc((shaft_radius + 5, knob_total_height - shaft_height + 3), (shaft_radius, knob_total_height - shaft_height))
    .lineTo(shaft_radius, knob_total_height)
    .lineTo(0, knob_total_height)
    .close()
)

base = profile.revolve()

result = base.faces(">Z").workplane().circle(thumb_pad_radius).cutBlind(-thumb_pad_depth)

result = result.faces(">Z").workplane().polarArray(count=mount_hole_count, radius=mount_hole_distance, startAngle=0, angle=360).hole(mount_hole_radius*2)

result = result.edges(">Z").chamfer(chamfer_distance)

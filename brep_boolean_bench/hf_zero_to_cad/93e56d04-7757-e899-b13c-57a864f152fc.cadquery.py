import cadquery as cq

outer_radius = 40.0
inner_radius = 15.0
shoulder_radius = 30.0
base_height = 20.0
shoulder_height = 30.0
top_height = 25.0
total_height = base_height + shoulder_height + top_height
surround_fillet = 2.0
d_hole_diameter = inner_radius * 2
slot_width = 5.0
slot_length = 12.0
slot_depth = 4.0
slot_setback = 3.0
slot_count = 6

result = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, 0)
    .lineTo(outer_radius, base_height)
    .lineTo(shoulder_radius, base_height)
    .lineTo(shoulder_radius, base_height + shoulder_height)
    .lineTo(outer_radius, base_height + shoulder_height)
    .lineTo(outer_radius, total_height)
    .lineTo(0, total_height)
    .lineTo(0, 0)
    .close()
    .revolve()
    .edges()
    .fillet(surround_fillet)
    .faces(">Z")
    .workplane()
    .hole(d_hole_diameter)
    .faces(">Z")
    .workplane()
    .polarArray(radius=outer_radius - slot_setback, startAngle=0, angle=360, count=slot_count)
    .rect(slot_width, slot_length)
    .cutBlind(-slot_depth)
)

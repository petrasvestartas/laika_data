import cadquery as cq

plate_width = 80.0
plate_height = 80.0
plate_thickness = 5.0
cutout_diameter = 30.0
lug_width = 15.0
lug_length = 20.0
lug_offset = 10.0
tap_hole_dia = 4.0
chamfer_dist = 1.0
rib_width = 8.0
rib_height = 3.0
rib_margin = 12.0

base = cq.Workplane('XY').rect(plate_width, plate_height).extrude(plate_thickness)

lug_positions = [
    (+plate_width/2 - lug_offset - lug_width/2, +plate_height/2 - lug_offset - lug_length/2),
    (-plate_width/2 + lug_offset + lug_width/2, +plate_height/2 - lug_offset - lug_length/2),
    (-plate_width/2 + lug_offset + lug_width/2, -plate_height/2 + lug_offset + lug_length/2),
    (+plate_width/2 - lug_offset - lug_width/2, -plate_height/2 + lug_offset + lug_length/2)
]

lug = cq.Workplane('XY').rect(lug_width, lug_length).extrude(plate_thickness)

result = base
for pos in lug_positions:
    result = result.union(lug.translate((pos[0], pos[1], 0)))

central_cut = cq.Workplane('XY').circle(cutout_diameter/2).extrude(plate_thickness + 0.1)
result = result.cut(central_cut)

for pos in lug_positions:
    result = result.faces('>Z').workplane().pushPoints([ (pos[0], pos[1]) ]).hole(tap_hole_dia, depth=plate_thickness + 0.2)

result = result.edges('|Z').chamfer(chamfer_dist)

rib_spacing = (plate_width - 2*rib_margin - 2*rib_width) / 1

rib_profile = cq.Workplane('XY').rect(rib_width, plate_height - 2*rib_margin).extrude(-rib_height)
result = result.union(rib_profile.translate(( -plate_width/2 + rib_margin + rib_width/2, 0, 0)))
result = result.union(rib_profile.translate(( +plate_width/2 - rib_margin - rib_width/2, 0, 0)))

result = result.faces('<Z').workplane().rect(plate_width - 2*rib_margin, rib_width).extrude(-rib_height)

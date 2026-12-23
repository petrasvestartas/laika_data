import cadquery as cq

rail_length = 100.0
rail_height = 30.0
rail_thickness = 12.0
slot_margin = 3.0
ts_slot_width = 18.0
ts_slot_depth = 8.0
ts_top_thickness = 4.0
fillet_radius = 1.0
rib_width = 5.0
rib_height = 20.0
rib_offset = 5.0
hole_diameter = 5.0
hole_spacing = 40.0

base = cq.Workplane("XY").rect(rail_length, rail_thickness).extrude(rail_height)

stem_height = rail_height - 2 * slot_margin - ts_top_thickness
profile = [
    (-ts_slot_depth/2, -stem_height/2),
    (-ts_slot_depth/2, stem_height/2),
    (-ts_slot_width/2, stem_height/2),
    (-ts_slot_width/2, stem_height/2 + ts_top_thickness),
    ( ts_slot_width/2, stem_height/2 + ts_top_thickness),
    ( ts_slot_width/2, stem_height/2),
    ( ts_slot_depth/2, stem_height/2),
    ( ts_slot_depth/2, -stem_height/2)
]

result = base.faces(">Y").workplane().polyline(profile).close().cutBlind(-ts_slot_depth)
result = result.faces(">Y").edges().fillet(fillet_radius)

rib_length = rail_length - 2 * rib_offset
result = result.faces(">Y").workplane().center(0, rib_height/2 + slot_margin).rect(rib_length, rib_height).extrude(rib_width)
result = result.faces("<Y").workplane().center(0, rib_height/2 + slot_margin).rect(rib_length, rib_height).extrude(-rib_width)

result = result.faces(">Y").workplane().center(-hole_spacing/2, rib_height/2 + slot_margin).hole(hole_diameter)
result = result.faces(">Y").workplane().center( hole_spacing/2, rib_height/2 + slot_margin).hole(hole_diameter)
result = result.faces("<Y").workplane().center(-hole_spacing/2, rib_height/2 + slot_margin).hole(hole_diameter)
result = result.faces("<Y").workplane().center( hole_spacing/2, rib_height/2 + slot_margin).hole(hole_diameter)

import cadquery as cq

block_length = 80
block_width = 60
block_thickness = 8
bezel_radius = 2
slot_width = 8
slot_length = 55
slot_offset_x = 35
boss_diameter = 30
boss_height = 2
hole_diameter = 5
hole_rows = 2
hole_cols = 3
hole_spacing_x = 20
hole_spacing_y = 25
rib_width = 5
rib_length = 70
rib_height = 2
chamfer_dist = 0.2
overlap = 0.2

# Base block with side slot
part = cq.Workplane('XY').box(block_length, block_width, block_thickness, centered=True)
part = part.faces('>Z').workplane().center(slot_offset_x, 0).rect(slot_width, slot_length).cutThruAll()
# Fillet outer vertical edges of base block (including slot edges)
part = part.edges('|Z').fillet(bezel_radius)
# Add boss with penetration into block
top_z = block_thickness / 2
part = part.workplane(offset=top_z - boss_height/2).circle(boss_diameter/2).extrude(boss_height)
# Add ribs with slight penetration
rib_y_positions = [-block_width/2 + rib_width, 0, block_width/2 - rib_width]
part = part.workplane(offset=top_z - overlap).pushPoints([(0, y) for y in rib_y_positions]).rect(rib_length, rib_width).extrude(rib_height + overlap)
# Drill hole pattern through entire thickness
part = part.faces('>Z').workplane().rarray(hole_spacing_x, hole_spacing_y, hole_cols, hole_rows).hole(hole_diameter)
# Chamfer top edges for safety
part = part.edges('>Z').chamfer(chamfer_dist)
result = part

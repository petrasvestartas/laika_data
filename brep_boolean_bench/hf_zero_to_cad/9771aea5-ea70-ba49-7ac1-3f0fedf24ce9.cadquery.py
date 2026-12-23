import cadquery as cq
panel_width = 80
panel_height = 30
panel_thickness = 2
hole_diameter = 5
row_spacing = 12
col_spacing = 8
num_cols = 8
fillet_radius = 0.5
chamfer_dist = 1
slot_width = 4
slot_length = 10
mount_hole_dia = 10
mount_hole_offset = 6

def base_plate():
    return cq.Workplane('XY').box(panel_width, panel_height, panel_thickness)

result = base_plate()

# grid of circular holes (two rows)
start_x = - (num_cols - 1) * col_spacing / 2
for col in range(num_cols):
    x = start_x + col * col_spacing
    for y_offset in (-row_spacing/2, row_spacing/2):
        result = result.faces('>Z').workplane().center(x, y_offset).hole(hole_diameter)

# linear pattern of rectangular slots along bottom edge
slot_count = 5
slot_spacing = (panel_width - 2*mount_hole_offset - slot_width) / (slot_count - 1)
for i in range(slot_count):
    x = -panel_width/2 + mount_hole_offset + i * slot_spacing
    result = result.faces('>Z').workplane().center(x, -panel_height/2 + slot_length/2 + 2).rect(slot_width, slot_length).cutBlind(-panel_thickness)

# mounting holes at corners
corner_positions = [
    (-panel_width/2 + mount_hole_offset,  panel_height/2 - mount_hole_offset),
    ( panel_width/2 - mount_hole_offset,  panel_height/2 - mount_hole_offset),
    (-panel_width/2 + mount_hole_offset, -panel_height/2 + mount_hole_offset),
    ( panel_width/2 - mount_hole_offset, -panel_height/2 + mount_hole_offset)
]
for (cx, cy) in corner_positions:
    result = result.faces('>Z').workplane().center(cx, cy).hole(mount_hole_dia)

# chamfer outer edges
result = result.edges('|Z').chamfer(chamfer_dist)
# fillet outer edges
result = result.edges('|Z').fillet(fillet_radius)

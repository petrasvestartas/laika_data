import cadquery as cq
panel_width = 100.0
panel_height = 80.0
panel_thickness = 2.0
hole_diameter = 12.0
hole_depth = 1.5
hole_fillet = 0.5
edge_chamfer = 0.5
grid_spacing_x = 20.0
grid_spacing_y = 20.0
rows = 3
cols = 4
margin = 10.0
slot_width = 10.0
slot_length = 30.0
slot_spacing = 25.0
rib_thickness = 1.0
rib_width = 10.0
rib_spacing = 15.0
result = cq.Workplane('XY').box(panel_width, panel_height, panel_thickness, centered=True)
result = result.edges('|Z').chamfer(edge_chamfer)
start_x = -panel_width/2 + margin
start_y = -panel_height/2 + margin
for row in range(rows):
    y = start_y + row * grid_spacing_y
    offset = (grid_spacing_x/2) if (row % 2) else 0.0
    for col in range(cols):
        x = start_x + offset + col * grid_spacing_x
        result = result.faces('>Z').workplane().center(x, y).hole(hole_diameter, depth=hole_depth)
result = result.edges('|Z').fillet(hole_fillet)
slot_start_y = -panel_height/2 + margin
for i in range(2):
    y = slot_start_y + i * slot_spacing
    result = (result.faces('>Z')
                .workplane()
                .center(panel_width/2 - margin, y)
                .rect(slot_width, slot_length)
                .cutBlind(-panel_thickness))
rib_count = int((panel_height - 2*margin) / rib_spacing) + 1
ribs = (cq.Workplane('XY')
            .rect(rib_width, rib_thickness)
            .rarray(rib_spacing, 0, rib_count, 1)
            .extrude(rib_thickness)
            .translate((0, 0, panel_thickness/2 - rib_thickness/2)))
result = result.union(ribs)

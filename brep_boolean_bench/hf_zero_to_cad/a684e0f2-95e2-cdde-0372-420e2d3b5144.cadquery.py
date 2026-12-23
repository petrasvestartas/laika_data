import cadquery as cq

# Parameters
panel_width = 80.0
panel_height = 60.0
panel_thickness = 5.0
stiffener_thickness = 2.0
stiffener_spacing = 12.0
hole_diameter = 8.0
hole_fillet_radius = 0.8
slot_width = 5.0
slot_length = 20.0

# Base panel
result = cq.Workplane('XY').box(panel_width, panel_height, panel_thickness)

# Stiffeners with rounded top profile
num_ribs = int((panel_height - stiffener_spacing) // (stiffener_spacing + stiffener_thickness))
for i in range(num_ribs):
    rib_center_y = -panel_height/2 + stiffener_spacing + i*(stiffener_spacing + stiffener_thickness)
    rib = (
        cq.Workplane('XY')
        .center(0, rib_center_y)
        .workplane(offset=panel_thickness/2)
        .moveTo(-panel_width/2 + 5, -stiffener_thickness/2)
        .lineTo(panel_width/2 - 5, -stiffener_thickness/2)
        .lineTo(panel_width/2 - 5, stiffener_thickness/2)
        .threePointArc((0, stiffener_thickness/2 + 2), (-panel_width/2 + 5, stiffener_thickness/2))
        .close()
        .extrude(stiffener_thickness)
    )
    result = result.union(rib)

# Mirrored rectangular pattern of clearance holes
hole_rows = 3
hole_cols = 4
hole_x_spacing = 12.0
hole_y_spacing = 15.0
start_x = -((hole_cols-1) * hole_x_spacing) / 2
start_y = -((hole_rows-1) * hole_y_spacing) / 2
for col in range(hole_cols):
    for row in range(hole_rows):
        x = start_x + col * hole_x_spacing
        y = start_y + row * hole_y_spacing
        result = (
            result
            .faces('>Z')
            .workplane()
            .center(x, y)
            .hole(hole_diameter)
        )
        result = (
            result
            .faces('>Z')
            .workplane()
            .center(-x, y)
            .hole(hole_diameter)
        )

# Fillet vertical edges of holes for safety
result = result.edges('|Z').fillet(hole_fillet_radius)

# Connector slots along bottom edge
slot_count = 3
slot_spacing = 25.0
slot_start_x = -((slot_count-1) * slot_spacing) / 2
for i in range(slot_count):
    sx = slot_start_x + i * slot_spacing
    result = (
        result
        .faces('>Z')
        .workplane()
        .center(sx, -panel_height/2 + 5)
        .rect(slot_width, slot_length)
        .cutBlind(-panel_thickness)
    )

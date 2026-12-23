import cadquery as cq

sheet_width = 80.0
sheet_height = 30.0
sheet_thickness = 2.0
corner_radius = 3.0
slot_width = 5.0
slot_length = 20.0
slot_offset_y = 0.0
tab_width = 15.0
tab_length = 10.0
tab_chamfer = 0.5
hole_diameter = 4.0
holes_top = 6
holes_bottom = 5
hole_spacing_x = 12.0
margin_y = 8.0
max_holes = max(holes_top, holes_bottom)
margin_x = (sheet_width - (max_holes - 1) * hole_spacing_x) / 2

# Base plate with filleted corners
base = (
    cq.Workplane("XY")
    .rect(sheet_width, sheet_height)
    .extrude(sheet_thickness)
    .edges("|Z")
    .fillet(corner_radius)
)

# Central slot to create flex region
slot = (
    cq.Workplane("XY")
    .center(0, slot_offset_y)
    .rect(slot_width, slot_length)
    .extrude(sheet_thickness)
)

base = base.cut(slot)

# Stamped tab on one short edge
tab = (
    cq.Workplane("XY")
    .center(0, sheet_height/2 + tab_length/2)
    .rect(tab_width, tab_length)
    .extrude(sheet_thickness)
)

base = base.union(tab)

# Chamfer on the outer edge of the tab (positive Y direction)
base = (
    base.edges("(>>Y) and >Z")
    .chamfer(tab_chamfer)
)

# Drill top row holes
top_points = [(margin_x + i*hole_spacing_x, sheet_height/2 - margin_y) for i in range(holes_top)]
base = (
    base.faces('>Z')
    .workplane()
    .pushPoints(top_points)
    .hole(hole_diameter)
)

# Drill bottom row holes
bottom_points = [(margin_x + i*hole_spacing_x, -sheet_height/2 + margin_y) for i in range(holes_bottom)]
result = (
    base.faces('>Z')
    .workplane()
    .pushPoints(bottom_points)
    .hole(hole_diameter)
)

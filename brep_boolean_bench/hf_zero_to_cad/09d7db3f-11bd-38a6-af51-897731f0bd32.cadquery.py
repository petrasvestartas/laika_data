import cadquery as cq

# Dimensions (units scaled to max 100)
base_length = 80.0
base_width = 60.0
plate_thickness = 8.0
tab_length = 20.0
tab_width = 10.0
hole_diameter = 5.0
hole_edge_margin = 10.0
slot_length = 30.0
slot_width = 10.0
chamfer_distance = 1.0
rib_width = 4.0
rib_height = 2.0
rib_spacing = 20.0

# Base plate
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(plate_thickness)
)
# Tab on +X side
tab_pos_x = base_length / 2 + tab_length / 2
tab_pos_y = 0.0
tab1 = (
    cq.Workplane("XY")
    .center(tab_pos_x, tab_pos_y)
    .rect(tab_length, tab_width)
    .extrude(plate_thickness)
)
# Tab on -X side
tab2 = (
    cq.Workplane("XY")
    .center(-tab_pos_x, tab_pos_y)
    .rect(tab_length, tab_width)
    .extrude(plate_thickness)
)
# Union base and tabs
result = base.union(tab1).union(tab2)

# Four mounting holes at corners
hole_positions = [
    (base_length / 2 - hole_edge_margin, base_width / 2 - hole_edge_margin),
    (-base_length / 2 + hole_edge_margin, base_width / 2 - hole_edge_margin),
    (-base_length / 2 + hole_edge_margin, -base_width / 2 + hole_edge_margin),
    (base_length / 2 - hole_edge_margin, -base_width / 2 + hole_edge_margin),
]
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

# Central rectangular slot through the plate (cut from bottom)
result = (
    result.faces("<Z")
    .workplane()
    .rect(slot_length, slot_width)
    .cutBlind(-plate_thickness)
)

# Internal reinforcement ribs on bottom face (horizontal bars)
num_ribs = int((base_width - 2 * hole_edge_margin) // rib_spacing) + 1
rib_start_y = -base_width / 2 + hole_edge_margin
for i in range(num_ribs):
    y_pos = rib_start_y + i * rib_spacing
    result = (
        result.faces("<Z")
        .workplane()
        .center(0, y_pos)
        .rect(base_length - 2 * hole_edge_margin, rib_width)
        .cutBlind(-rib_height)
    )

# Apply chamfer to all outer vertical edges
result = result.edges("|Z").chamfer(chamfer_distance)

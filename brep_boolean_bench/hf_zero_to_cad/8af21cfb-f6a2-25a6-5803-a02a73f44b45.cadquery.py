import cadquery as cq
panel_width = 80
panel_height = 100
panel_thickness = 5
edge_chamfer = 0.8
rib_width = 30
rib_height = 40
tab_width = 20
tab_height = 10
hole_diameter = 2.5
hole_spacing = 15
hole_count = 5
slot_width = 8
slot_height = 20
slot_spacing = 30
edge_margin = 5
# Base panel with composite outline
result = (
    cq.Workplane("XY")
    .moveTo(-panel_width/2, -panel_height/2)
    .lineTo(panel_width/2, -panel_height/2)
    .lineTo(panel_width/2, panel_height/2 - tab_height)
    .lineTo(tab_width/2, panel_height/2)
    .lineTo(-tab_width/2, panel_height/2)
    .lineTo(-panel_width/2, panel_height/2 - tab_height)
    .lineTo(-panel_width/2, -panel_height/2)
    .close()
    .extrude(panel_thickness)
)
# Central rib reinforcement
rib = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(rib_width, rib_height)
    .extrude(panel_thickness)
)
result = result.union(rib)
# Chamfer outer edges
result = result.edges().chamfer(edge_chamfer)
# Linear array of tapped holes on top face
result = (
    result.faces(">Z")
    .workplane()
    .rarray(hole_spacing, 0, hole_count, 1, center=True)
    .hole(hole_diameter)
)
# Add three side slots on left edge
for i in range(3):
    result = (
        result.faces("<X")
        .workplane()
        .center(-panel_width/2 + edge_margin, -panel_height/2 + edge_margin + i*slot_spacing)
        .rect(slot_width, slot_height)
        .cutThruAll()
    )

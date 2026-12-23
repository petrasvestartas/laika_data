import cadquery as cq
panel_width = 100
panel_height = 60
panel_thickness = 4
corner_radius = 5
tab_height = 12
hole_diameter = 10.5
hole_spacing = 20
hole_count = 4
hole_offset_x = -30
chamfer_dist = 0.8
rib_width = 5
rib_height = 30
rib_thickness = 2
rib_spacing = 25
# base profile with rectangle and central boss circle
base_profile = cq.Sketch().rect(panel_width, panel_height, mode='a').circle(10, mode='a')
panel = cq.Workplane('XY').placeSketch(base_profile).extrude(panel_thickness)
# add top tab
top_tab = (
    cq.Workplane('XY')
    .center(0, panel_height/2 + tab_height/2)
    .rect(panel_width, tab_height)
    .extrude(panel_thickness)
)
# add bottom tab
bottom_tab = (
    cq.Workplane('XY')
    .center(0, -panel_height/2 - tab_height/2)
    .rect(panel_width, tab_height)
    .extrude(panel_thickness)
)
# add ribs on left side as an array
rib = (
    cq.Workplane('XY')
    .center(-panel_width/2 + rib_width/2 + 5, 0)
    .rarray(0, rib_spacing, 1, int((panel_height - 2*5)/rib_spacing) + 1)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)
# combine base geometry
result = panel.union(top_tab).union(bottom_tab).union(rib)
# linear pattern of clearance holes on front face
result = (
    result.faces('>Z')
    .workplane()
    .center(hole_offset_x, 0)
    .rarray(hole_spacing, 0, hole_count, 1)
    .hole(hole_diameter)
)
# chamfer outer edges
result = result.edges().chamfer(chamfer_dist)

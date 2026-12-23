import cadquery as cq

body_dia = 60.0
body_height = 70.0
inlet_dia = 30.0
inlet_depth = 15.0
central_hole_dia = 10.0
chamfer_dist = 2.0
rib_thick = 4.0
rib_height = 8.0
rib_base_z = 30.0
groove_dia = 20.0
groove_width = 2.0
groove_z = 60.0
tab_width = 15.0
tab_height = 8.0
tab_thickness = 4.0
tab_center_z = 35.0
num_tabs = 4

result = (
    cq.Workplane('XY')
    .circle(body_dia / 2)
    .extrude(body_height)
)
result = (
    result
    .faces('>Z')
    .workplane()
    .circle(inlet_dia / 2)
    .cutBlind(-inlet_depth)
    .faces('>Z')
    .edges()
    .chamfer(chamfer_dist)
)
result = (
    result
    .faces('>Z')
    .workplane()
    .hole(central_hole_dia)
)

rib_sketch = (
    cq.Sketch()
    .circle((body_dia / 2) + rib_thick / 2)
    .circle((body_dia / 2) - rib_thick / 2)
)
rib = (
    cq.Workplane('XY')
    .add(rib_sketch)
    .extrude(rib_height)
    .translate((0, 0, rib_base_z))
).val()
result = result.union(rib)

groove = (
    cq.Workplane('XY')
    .circle(groove_dia / 2 + groove_width / 2)
    .circle(groove_dia / 2 - groove_width / 2)
    .extrude(5)
    .translate((0, 0, groove_z))
)
result = result.cut(groove)

base_tab = (
    cq.Workplane('XY')
    .box(tab_width, tab_thickness, tab_height)
    .translate((body_dia / 2 + tab_thickness / 2, 0, tab_center_z))
    .val()
)

tabs_wp = cq.Workplane('XY').add(base_tab)
for i in range(1, num_tabs):
    angle = 360.0 / num_tabs * i
    rotated = base_tab.rotate((0, 0, 0), (0, 0, 1), angle)
    tabs_wp = tabs_wp.union(rotated)

tabs = tabs_wp.val()
result = result.union(tabs)

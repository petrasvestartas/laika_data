import cadquery as cq

# test left tab creation
tab_thickness = 4.0
plate_width = 100.0
plate_height = 80.0
tab_width = 20.0
tab_hole_dia = 3.0

left_tab = (
    cq.Workplane("XY")
    .box(tab_thickness, plate_height/2, tab_width)
    .translate((-plate_width/2 - tab_thickness/2, 0, 0))
    .faces("<X")
    .workplane()
    .hole(tab_hole_dia)
)

result = left_tab

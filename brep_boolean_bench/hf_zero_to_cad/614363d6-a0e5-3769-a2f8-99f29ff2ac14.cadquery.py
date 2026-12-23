import cadquery as cq

plate_length = 80.0
plate_width = 40.0
plate_thickness = 8.0
tab_length = 20.0
tab_width = 15.0
wall_thickness = 2.0
chamfer_size = 2.0

base = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_thickness)

tab = cq.Workplane("XY").center(0, plate_width/2 + tab_width/2).rect(tab_length, tab_width).extrude(plate_thickness)
bracket = base.union(tab)
bracket = bracket.edges("|Z").chamfer(chamfer_size)
bracket = bracket.shell(wall_thickness)
result = bracket

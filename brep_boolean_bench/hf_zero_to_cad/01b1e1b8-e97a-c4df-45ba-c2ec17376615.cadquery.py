import cadquery as cq
import math

plate_length = 80.0
plate_width = 30.0
plate_thickness = 8.0
web_height = 30.0
web_thickness = 6.0
gusset_thickness = 6.0
gusset_length = 25.0
rib_height = 4.0
rib_width = 12.0
clearance_hole_dia = 10.5
hole_center_x = 40.0
chamfer_dist = 0.5

plate = (cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness))

rib = (cq.Workplane('XY')
    .center(0, plate_width/2 - rib_width/2)
    .rect(rib_height, rib_width)
    .extrude(plate_thickness))

plate = plate.union(rib)

web = (cq.Workplane('XY')
    .box(web_thickness, plate_thickness, web_height)
    .translate((plate_length/2,
                plate_width/2 + plate_thickness/4,
                plate_thickness + web_height/2)))

gusset_block = (cq.Workplane('XY')
    .box(gusset_thickness, gusset_length, web_height)
    .translate((plate_length/2 - gusset_thickness/2,
                plate_width/2 + plate_thickness/2 + gusset_length/2,
                plate_thickness + web_height/2)))

cut_tool = (cq.Workplane('XY')
    .box(gusset_thickness*2, gusset_length*2, web_height*2)
    .translate((plate_length/2 - gusset_thickness/2,
                plate_width/2 + plate_thickness/2 + gusset_length/2,
                plate_thickness + web_height/2))
    .rotate((0,0,0), (0,0,1), -45))

gusset = gusset_block.cut(cut_tool)

result = plate.union(web).union(gusset)

hole_center_y = plate_width/2 + plate_thickness/2
result = (result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .moveTo(hole_center_x, hole_center_y)
    .hole(clearance_hole_dia))

result = result.edges().chamfer(chamfer_dist)

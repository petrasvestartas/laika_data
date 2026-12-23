import cadquery as cq

plate_length = 100.0
plate_width = 80.0
plate_thickness = 5.0
edge_chamfer = 0.5

pocket_length = 60.0
pocket_width = 40.0
pocket_depth = 3.0
pocket_central_hole_dia = 8.0

hole_dia = 6.0
hole_spacing_x = 30.0
hole_spacing_y = 30.0
hole_rows = 2
hole_cols = 3
hole_offset_x = (plate_length - (hole_cols-1)*hole_spacing_x)/2
hole_offset_y = (plate_width - (hole_rows-1)*hole_spacing_y)/2

rib_thickness = 3.0
rib_width = 8.0
rib_height = 2.0

tab_length = 15.0
tab_width = 10.0
tab_height = 4.0

result = (cq.Workplane("XY")
          .rect(plate_length, plate_width)
          .extrude(plate_thickness))

result = result.edges("|Z").chamfer(edge_chamfer)

pocket_sketch = (cq.Sketch()
                 .rect(pocket_length, pocket_width)
                 .circle(pocket_central_hole_dia/2, mode='s'))

result = (result.faces(">Z")
          .workplane()
          .placeSketch(pocket_sketch)
          .cutBlind(-pocket_depth))

hole_positions = []
for i in range(hole_cols):
    for j in range(hole_rows):
        x = -plate_length/2 + hole_offset_x + i*hole_spacing_x
        y = -plate_width/2 + hole_offset_y + j*hole_spacing_y
        hole_positions.append((x, y))

result = (result.faces(">Z")
          .workplane()
          .pushPoints(hole_positions)
          .hole(hole_dia, depth=plate_thickness))

rib = (cq.Workplane("XY")
       .rect(rib_width, rib_height)
       .extrude(rib_thickness))

rib1 = rib.translate((0, plate_width/2 - rib_height/2, plate_thickness))
rib2 = rib.translate((0, -plate_width/2 + rib_height/2, plate_thickness))

result = result.union(rib1).union(rib2)

tab = (cq.Workplane("XY")
       .rect(tab_width, tab_length)
       .extrude(tab_height))

tab1 = tab.translate((plate_length/2 - tab_width/2, 0, plate_thickness))
tab2 = tab.translate((-plate_length/2 + tab_width/2, 0, plate_thickness))

result = result.union(tab1).union(tab2)

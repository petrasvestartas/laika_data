import cadquery as cq

plate_width = 80.0
plate_height = 60.0
plate_thickness = 5.0
gusset_height = 40.0
gusset_thickness = 4.0
gusset_length = 30.0
hole_clearance = 3.5
cbore_diameter = 6.0
cbore_depth = 2.0
fillet_radius = 0.5
hole_pattern_count = 4
hole_spacing = 20.0
edge_clearance = 10.0

result = cq.Workplane('XY').box(plate_width, plate_height, plate_thickness)
result = (result.faces('>Z')
          .workplane()
          .pushPoints([(edge_clearance + i*hole_spacing, plate_height/2 - edge_clearance) for i in range(hole_pattern_count)])
          .cboreHole(hole_clearance, cbore_diameter, cbore_depth))
result = (result.faces('>Z')
          .workplane()
          .center(0, 0)
          .cboreHole(hole_clearance, cbore_diameter, cbore_depth))
result = (result.faces('>X')
          .workplane(centerOption='CenterOfBoundBox')
          .lineTo(gusset_length/2, -gusset_height/2)
          .lineTo(gusset_length/2, gusset_height/2)
          .close()
          .extrude(-gusset_thickness))
result = result.edges().fillet(fillet_radius)

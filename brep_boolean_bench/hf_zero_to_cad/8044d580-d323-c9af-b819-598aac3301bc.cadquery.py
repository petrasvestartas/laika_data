import cadquery as cq
overall_length = 80.0
outer_diameter = 30.0
hub_diameter = 20.0
hub_thickness = 15.0
keyway_width = 5.0
keyway_depth = 6.0
keyway_length_factor = 0.8
pin_hole_diameter = 6.0
pin_hole_recess_depth = 8.0
chamfer_dist = 1.0
pocket_width = outer_diameter * 0.6
pocket_height = hub_thickness * 0.5
pocket_depth = outer_diameter * 0.2

result = cq.Workplane('XY').cylinder(height=overall_length, radius=outer_diameter/2)

hub_offset = (overall_length - hub_thickness)/2
hub_cyl = cq.Workplane('XY').cylinder(height=hub_thickness, radius=hub_diameter/2).translate((0,0,hub_offset))
result = result.cut(hub_cyl)

result = (result.faces('>Z')
          .workplane()
          .center(0, overall_length/4)
          .rect(pocket_width, pocket_height)
          .cutBlind(-pocket_depth))

keyway_length = hub_thickness * keyway_length_factor
keyway_box = (cq.Workplane('XY')
              .box(keyway_length, keyway_depth, keyway_depth)
              .rotate((0,0,0), (0,1,0), 90)
              .translate((outer_diameter/2 - keyway_depth/2, 0, overall_length/2))
             )
result = result.cut(keyway_box)

pin_cyl = (cq.Workplane('XY')
           .cylinder(pin_hole_recess_depth, pin_hole_diameter/2)
           .rotate((0,0,0), (0,1,0), 90)
           .translate((-(outer_diameter/2 - pin_hole_recess_depth/2), 0, overall_length/2)))
result = result.cut(pin_cyl)

result = result.edges().chamfer(chamfer_dist)

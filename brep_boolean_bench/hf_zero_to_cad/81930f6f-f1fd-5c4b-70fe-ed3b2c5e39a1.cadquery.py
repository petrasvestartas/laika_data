import cadquery as cq

base_plate_size = 80
base_thickness = 8
column_radius = 15
column_height = 60
rib_width = 20
rib_depth = 10
rib_step = 25
rib_height = 30
chamfer_dist = 2
hole_dia = 6
hole_margin = 20

base = cq.Workplane('XY').rect(base_plate_size, base_plate_size).extrude(base_thickness)

hole_offset = base_plate_size/2 - hole_margin
hole_points = [( hole_offset,  hole_offset),
               ( hole_offset, -hole_offset),
               (-hole_offset,  hole_offset),
               (-hole_offset, -hole_offset)]
base = base.faces('>Z').workplane().pushPoints(hole_points).hole(hole_dia)

column = cq.Workplane('XY').circle(column_radius).extrude(column_height).translate((0, 0, base_thickness))

rib_lower = (cq.Workplane('XY')
            .box(rib_depth, rib_width, rib_step)
            .translate((column_radius + rib_depth/2, 0, base_thickness + rib_step/2)))

rib_upper = (cq.Workplane('XY')
            .box(rib_depth, rib_width * 0.6, rib_height)
            .translate((column_radius + rib_depth/2, 0, base_thickness + rib_step + rib_height/2)))

result = (base.union(column)
          .union(rib_lower)
          .union(rib_upper)
          .faces('>Z')
          .edges()
          .chamfer(chamfer_dist)
          )
import cadquery as cq

outer_dia = 80.0
height = 70.0
wall_thick = 5.0
rib_thickness = 4.0
rib_height = 12.0
rib_count = 12
sensor_pocket_width = 20.0
sensor_pocket_height = 15.0
sensor_pocket_depth = 8.0
chamfer_dist = 1.0

body = cq.Workplane('XY').circle(outer_dia / 2).extrude(height)
body = body.shell(-wall_thick)
body = body.faces('>Z').edges().chamfer(chamfer_dist)
body = body.faces('<Z').edges().chamfer(chamfer_dist)

for i in range(rib_count):
    angle = i * 360.0 / rib_count
    rib = (cq.Workplane('XY')
           .center(outer_dia / 2, 0)
           .rect(rib_thickness, rib_height)
           .extrude(height)
           .rotate((0, 0, 0), (0, 0, 1), angle))
    body = body.union(rib)

pocket = (cq.Workplane('XY')
          .box(sensor_pocket_depth, sensor_pocket_width, sensor_pocket_height)
          .translate((outer_dia / 2 - wall_thick - sensor_pocket_depth / 2,
                      0,
                      height / 2)))
body = body.cut(pocket)

result = body
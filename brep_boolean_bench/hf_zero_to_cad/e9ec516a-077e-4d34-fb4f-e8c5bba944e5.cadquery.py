import cadquery as cq

outer_dia = 80.0
outer_h = 15.0
wall_thk = 2.0
slot_width = 8.0
slot_height = 12.0
slot_offset = 10.0
slot_chamfer = 0.5
edge_chamfer = 1.0
hole_dia = 4.0
hole_count = 4
hole_radius = outer_dia/2 - wall_thk - 2.0
rib_width = 6.0
rib_height = 5.0
rib_thk = 1.0
rib_count = 4

result = (cq.Workplane("XY")
          .circle(outer_dia/2)
          .extrude(outer_h)
          .edges()
          .chamfer(edge_chamfer)
          .faces(">Z")
          .shell(-wall_thk))

slot_sketch = (cq.Sketch()
               .rect(slot_width, slot_height)
               .edges()
               .fillet(slot_width/2))

result = (result
          .faces(">Z")
          .workplane()
          .center(slot_offset, 0)
          .placeSketch(slot_sketch)
          .cutBlind(-(outer_h - wall_thk)))

result = (result
          .edges()
          .chamfer(slot_chamfer))

result = (result
          .faces(">Z")
          .workplane()
          .polarArray(radius=hole_radius, angle=360, startAngle=0, count=hole_count)
          .hole(hole_dia))

rib_sketch = (cq.Sketch()
              .rect(rib_width, rib_height))

result = (result
          .faces(">Z")
          .workplane()
          .polarArray(radius=outer_dia/2 - wall_thk - rib_width/2,
                      angle=360,
                      startAngle=30,
                      count=rib_count)
          .placeSketch(rib_sketch)
          .extrude(rib_thk))

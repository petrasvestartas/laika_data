import cadquery as cq
bracket_length = 60.0
bracket_width = 30.0
bracket_thickness = 8.0
recess_width = 20.0
recess_height = 12.0
slot_width = 4.0
slot_length = 12.0
clearance_hole_dia = 14.0
mount_hole_dia = 5.0
mount_hole_spacing = 40.0
rib_width = 5.0
rib_height = 6.0
rib_extrude = 6.0
chamfer_size = 1.0
# composite sketch for base profile
sk = cq.Sketch()
sk = sk.rect(bracket_length, bracket_width)
sk = sk.rect(recess_width, recess_height, mode='s')
sk = sk.slot(slot_width, slot_length, mode='s')
base = cq.Workplane('XY').placeSketch(sk).extrude(bracket_thickness)
result = (base
          .faces('>Z').workplane().hole(clearance_hole_dia)
          .faces('>Z').workplane().rarray(mount_hole_spacing, 0, 2, 1).hole(mount_hole_dia)
          .faces('>Z').workplane().pushPoints([(-bracket_length/4, 0), (bracket_length/4, 0)]).rect(rib_width, rib_height).extrude(rib_extrude)
          .edges('|Z').chamfer(chamfer_size)
         )
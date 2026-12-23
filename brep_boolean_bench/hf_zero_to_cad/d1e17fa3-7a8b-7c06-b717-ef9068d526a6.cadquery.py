import cadquery as cq
plate_length = 80
plate_width = 50
plate_thickness = 8
recess_radius = 15
recess_depth = 4
recess_fillet = 0.5
hole_diameter = 5
csk_diameter = 10
csk_angle = 90
csk_depth = plate_thickness
rib_thickness = 4
rib_width = 6
rib_length = 30
rib_offset_x = plate_length/4
rib_offset_y = plate_width/4
slot_length = 20
slot_width = 4
slot_offset = plate_length/2 - 10
result = cq.Workplane("XY").box(plate_length, plate_width, plate_thickness)
recess = cq.Workplane("XY").center(0, 0).cylinder(recess_depth, recess_radius)
recess = recess.edges().fillet(recess_fillet)
result = result.cut(recess)
hole_positions = [(-plate_length/3, 0), (0, 0), (plate_length/3, 0)]
result = result.faces(">Z").workplane().pushPoints(hole_positions).cskHole(hole_diameter, csk_diameter, csk_angle, csk_depth)
rib1 = cq.Workplane("XY").center(-rib_offset_x, -rib_offset_y).rect(rib_length, rib_width).extrude(rib_thickness)
rib1 = rib1.translate((0, 0, -plate_thickness/2 - rib_thickness/2))
rib2 = cq.Workplane("XY").center(rib_offset_x, -rib_offset_y).rect(rib_length, rib_width).extrude(rib_thickness)
rib2 = rib2.translate((0, 0, -plate_thickness/2 - rib_thickness/2))
result = result.union(rib1).union(rib2)
slot1 = (
    cq.Workplane("XY")
    .center(-slot_offset, 0)
    .rect(slot_length, slot_width)
    .extrude(plate_thickness/2)
    .translate((0, 0, plate_thickness/4))
)
slot2 = (
    cq.Workplane("XY")
    .center(slot_offset, 0)
    .rect(slot_length, slot_width)
    .extrude(plate_thickness/2)
    .translate((0, 0, plate_thickness/4))
)
result = result.cut(slot1).cut(slot2)

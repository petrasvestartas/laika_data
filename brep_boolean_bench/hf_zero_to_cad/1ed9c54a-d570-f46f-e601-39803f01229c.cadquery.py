import cadquery as cq

length = 80.0
height = 30.0
thickness = 5.0
chamfer_distance = 2.0
slot_length = 12.0
slot_width = 4.0
slot_bottom_offset = 5.0
slot_spacing = 20.0
guss_width = 20.0
guss_height = 12.0
guss_overlap = 0.5

p0 = (-length/2 + chamfer_distance, -height/2)
p1 = (-length/2, -height/2 + chamfer_distance)
p2 = (-length/2, height/2)
p3 = ( length/2, height/2)
p4 = ( length/2, -height/2)

base = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2, p3, p4, p0])
    .close()
    .extrude(thickness)
)

slot1_center = (-slot_spacing/2, -height/2 + slot_bottom_offset + slot_width/2)
slot2_center = ( slot_spacing/2, -height/2 + slot_bottom_offset + slot_width/2)

base = (
    base.faces(">Z")
    .workplane()
    .pushPoints([slot1_center, slot2_center])
    .rect(slot_length, slot_width)
    .cutBlind(thickness)
)

gusset = (
    cq.Workplane("XY")
    .transformed(offset=(-length/2, height/2, thickness - guss_overlap))
    .polyline([(0,0), (guss_width,0), (0,-guss_height)])
    .close()
    .extrude(thickness + guss_overlap)
)

result = base.union(gusset)

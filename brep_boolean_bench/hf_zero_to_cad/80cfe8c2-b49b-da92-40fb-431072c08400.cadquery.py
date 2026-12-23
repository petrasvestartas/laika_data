import cadquery as cq

plate_length = 60.0
plate_width = 50.0
plate_thickness = 8.0
boss_dia = 20.0
boss_height = 6.0
slot_width = 8.0
slot_length = 70.0
stud_dia = 4.0
stud_spacing_x = 20.0
stud_spacing_y = 15.0
fillet_radius = 2.0
chamfer_size = 0.5
cbore_r1 = 2.0
cbore_r2 = 4.5
cbore_depth = 2.5

base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

slot_h = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(slot_length, slot_width)
    .extrude(plate_thickness + 0.1)
)
slot_v = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(slot_width, slot_length)
    .extrude(plate_thickness + 0.1)
)
base = base.cut(slot_h).cut(slot_v)

boss = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(boss_dia / 2)
    .extrude(boss_height)
)
result = base.union(boss)

result = (
    result.faces(">Z").workplane()
    .center(-stud_spacing_x, -stud_spacing_y / 2)
    .rarray(stud_spacing_x, stud_spacing_y, 3, 2)
    .cboreHole(cbore_r1, cbore_r2, cbore_depth)
)

result = result.edges("|Z").fillet(fillet_radius)
result = result.faces(">Z").chamfer(chamfer_size)

import cadquery as cq

bracket_length = 80
bracket_width = 30
bracket_thickness = 8
gusset_width = 40
gusset_length = bracket_length/2
hinge_hole_diameter = 6
mounting_hole_diameter = 4
hole_spacing = 20
row_count = 3
chamfer_size = 1
rib_height = 12
rib_thickness = 3
notch_depth = 5
notch_width = 15

base = cq.Workplane("XY").box(bracket_width, bracket_length, bracket_thickness, centered=(True, True, False))

gusset = (
    cq.Workplane("XY")
    .transformed(offset=(bracket_width/2, 0, 0))
    .box(gusset_width, gusset_length, bracket_thickness, centered=(False, True, False))
)

solid = base.union(gusset)

notch_center_x = bracket_width/2 - notch_depth/2
solid = solid.faces(">Z").workplane().center(notch_center_x, 0).rect(notch_width, notch_depth).cutBlind(notch_depth)

rib = (
    cq.Workplane("XY")
    .transformed(offset=(bracket_width + gusset_width/2, 0, bracket_thickness))
    .rect(rib_thickness, rib_height)
    .extrude(rib_thickness)
)
solid = solid.union(rib)

hinge_center_x = bracket_width/2 - hinge_hole_diameter/2 - chamfer_size
solid = solid.faces(">Z").workplane().center(hinge_center_x, 0).hole(hinge_hole_diameter)

start_y = -((row_count - 1) * hole_spacing) / 2
mounting_positions = [(bracket_width/2 - mounting_hole_diameter/2 - chamfer_size, start_y + i * hole_spacing) for i in range(row_count)]
solid = solid.faces(">Z").workplane().pushPoints(mounting_positions).hole(mounting_hole_diameter)

solid = solid.edges("(>Z and (|X or |Y))").chamfer(chamfer_size)

result = solid
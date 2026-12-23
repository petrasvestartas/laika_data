import cadquery as cq

head_height = 8.0
head_diameter = 30.0
head_fillet_radius = 2.0
shank_length = 60.0
shank_diameter_bottom = 12.0
shank_diameter_top = 8.0
wall_thickness = 1.5
chamfer_distance = 0.8
slot_width = 5.0
slot_depth = 2.0
slot_length = 20.0

profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(shank_diameter_bottom/2, 0)
    .lineTo(shank_diameter_top/2, shank_length - head_height)
    .lineTo(head_diameter/2, shank_length)
    .lineTo(head_diameter/2, shank_length + head_height)
    .lineTo(0, shank_length + head_height)
    .close()
)

solid = profile.revolve()

solid = solid.faces(">Z").edges().chamfer(chamfer_distance)
solid = solid.faces(">Z").edges().fillet(head_fillet_radius)

solid = (
    solid.faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(slot_width, slot_length)
    .cutBlind(-slot_depth)
)

result = solid.shell(wall_thickness)

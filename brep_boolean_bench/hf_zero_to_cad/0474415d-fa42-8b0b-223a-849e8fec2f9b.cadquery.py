import cadquery as cq

# Parameters
outer_length = 80.0
outer_width = 50.0
outer_height = 20.0
wall_thickness = 2.0
cavity_length = 60.0
cavity_width = 30.0
cavity_depth = 8.0
opening_length = 40.0
opening_width = 12.0
opening_depth = 5.0
bevel_size = 0.8
mount_hole_dia = 2.0
mount_hole_spacing_x = 30.0
mount_hole_spacing_y = 20.0
edge_fillet = 0.5

result = (
    cq.Workplane("XY")
    .box(outer_length, outer_width, outer_height, centered=(True, True, False))
    .faces(">Z or <Z")
    .shell(-wall_thickness)
    .faces(">Z")
    .workplane(offset=-wall_thickness)
    .rect(cavity_length, cavity_width)
    .cutBlind(-cavity_depth)
    .faces(">Y")
    .workplane()
    .rect(opening_length, opening_width)
    .cutBlind(-opening_depth)
    .faces(">Y")
    .edges("|Z")
    .chamfer(bevel_size)
    .faces(">X")
    .workplane()
    .rarray(mount_hole_spacing_x, mount_hole_spacing_y, 2, 2)
    .hole(mount_hole_dia)
    .faces("<X")
    .workplane()
    .rarray(mount_hole_spacing_x, mount_hole_spacing_y, 2, 2)
    .hole(mount_hole_dia)
    .edges("|Z")
    .fillet(edge_fillet)
)

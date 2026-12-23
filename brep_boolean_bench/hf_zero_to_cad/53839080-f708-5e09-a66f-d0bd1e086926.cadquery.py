import cadquery as cq

outer_length = 70.0
outer_width = 45.0
outer_height = 20.0
wall_thickness = 2.0
slot_width = 8.0
slot_depth = outer_width - 2 * wall_thickness - 2.0
slot_height = outer_height - 4.0
chamfer_dist = 1.0
mount_hole_dia = 3.0
mount_hole_margin = 4.0
pocket_length = 30.0
pocket_width = 20.0
pocket_depth = 3.0
rib_thickness = 3.0
rib_height = 4.0

result = (
    cq.Workplane('XY')
    .box(outer_length, outer_width, outer_height, centered=(True, True, False))
    .shell(-wall_thickness)
    .faces('>X')
    .workplane(centerOption='CenterOfMass')
    .rect(slot_width, slot_height)
    .cutBlind(-slot_depth)
    .faces('>Z')
    .edges('|X or |Y or |Z')
    .chamfer(chamfer_dist)
    .faces('>Z')
    .rect(outer_length - 2 * mount_hole_margin, outer_width - 2 * mount_hole_margin, forConstruction=True)
    .vertices()
    .hole(mount_hole_dia)
    .faces('>Z')
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
    .faces('>Z')
    .workplane()
    .rect(outer_length - 2 * wall_thickness, rib_thickness)
    .extrude(rib_height, combine=True)
)

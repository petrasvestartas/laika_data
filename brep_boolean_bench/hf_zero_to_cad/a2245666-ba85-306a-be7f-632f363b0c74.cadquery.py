import cadquery as cq

chute_length = 80.0
chute_width = 40.0
chute_height = 30.0
wall_thickness = 3.0
v_top_width = 20.0
v_depth = 12.0
rib_width = 4.0
rib_height = 8.0
rib_spacing = 12.0
rib_thickness = wall_thickness
counterbore_through_dia = 4.0
counterbore_diameter = 6.0
counterbore_depth = 2.0
chamfer_size = 0.5

result = (
    cq.Workplane("XY")
    .box(chute_length, chute_width, chute_height, centered=(True, True, False))
    .edges("|Z")
    .chamfer(chamfer_size)
    .faces(">Z")
    .workplane()
    .moveTo(-v_top_width/2, 0)
    .lineTo(0, -v_depth)
    .lineTo(v_top_width/2, 0)
    .close()
    .cutBlind(-v_depth)
    .cboreHole(counterbore_through_dia, counterbore_diameter, counterbore_depth)
    .faces(">Y")
    .workplane()
    .rarray(rib_spacing, 0, int(chute_length / rib_spacing), 1)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
    .faces("<Y")
    .workplane()
    .rarray(rib_spacing, 0, int(chute_length / rib_spacing), 1)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

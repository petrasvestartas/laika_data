import cadquery as cq
panel_size = 80.0
panel_thickness = 5.0
hole_diameter = 4.0
hole_spacing = 12.0
hole_count = 5
hole_depth = 3.0
emboss_width = 30.0
emboss_height = 30.0
emboss_relief = 2.0
boss_diameter = 10.0
boss_extra_factor = 1.5
chamfer_dist = 0.8
result = cq.Workplane('XY').box(panel_size, panel_size, panel_thickness)
result = (
    result
    .faces('>Z')
    .workplane()
    .center(0, -(hole_count - 1) * hole_spacing / 2)
    .rarray(0, hole_spacing, 1, hole_count)
    .circle(hole_diameter / 2)
    .cutBlind(hole_depth)
)
# emboss base rectangle on top face
result = (
    result
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .rect(emboss_width, emboss_height)
    .extrude(emboss_relief)
)
# central cylindrical boss on new top face
result = (
    result
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .circle(boss_diameter / 2)
    .extrude(emboss_relief * boss_extra_factor)
)
result = result.edges('|Z').chamfer(chamfer_dist)

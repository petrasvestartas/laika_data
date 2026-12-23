import cadquery as cq

coupler_length = 80.0
cylinder_radius = 12.0
cylinder_section_length = 60.0
knurl_count = 12
knurl_depth = 1.0
knurl_width = 2.0
knurl_height = 4.0
tab_width = 20.0
tab_height = 15.0
tab_thickness = 6.0
tab_offset_z = 0.0
chamfer_distance = 0.5

base_cylinder = cq.Workplane('XY').circle(cylinder_radius).extrude(coupler_length)

knurl_piece = (
    cq.Workplane('XY')
    .center(cylinder_radius + knurl_depth / 2, 0)
    .rect(knurl_width, knurl_height)
    .extrude(knurl_depth)
)
knurl_assembly = knurl_piece
for i in range(1, knurl_count):
    angle = i * 360.0 / knurl_count
    rotated = knurl_piece.rotate((0, 0, 0), (0, 0, 1), angle)
    knurl_assembly = knurl_assembly.union(rotated)

tab_base = (
    cq.Workplane('YZ', origin=(cylinder_radius, 0, tab_offset_z))
    .rect(tab_width, tab_height)
    .extrude(tab_thickness)
)
second_tab = tab_base.rotate((0, 0, 0), (0, 0, 1), 180)
all_tabs = tab_base.union(second_tab)

tab_chamfered = all_tabs.edges().chamfer(chamfer_distance)

result = base_cylinder.union(knurl_assembly).union(tab_chamfered)

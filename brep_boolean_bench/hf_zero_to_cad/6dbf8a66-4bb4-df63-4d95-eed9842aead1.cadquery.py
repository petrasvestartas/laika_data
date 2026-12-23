import cadquery as cq

trough_length = 80.0
trough_width = 40.0
trough_depth = 30.0
wall_thickness = 3.0
rib_height = 10.0
rib_thickness = 5.0
rib_spacing = 12.0
blind_hole_dia = 6.0
blind_hole_depth = 12.0
chamfer_size = 1.0

outer = cq.Workplane('XY').box(trough_length, trough_width, trough_depth, centered=(True, True, False))
outer = outer.edges('|Z').chamfer(chamfer_size)

inner_cut = (
    cq.Workplane('XY')
    .workplane(offset=trough_depth)
    .rect(trough_length - 2 * wall_thickness, trough_width - 2 * wall_thickness)
    .extrude(-(trough_depth - wall_thickness))
)
result = outer.cut(inner_cut)

rib_length = trough_length - 2 * wall_thickness
rib_base_z = wall_thickness
rib_positions_y = [-rib_spacing, 0, rib_spacing]
for y in rib_positions_y:
    rib = (
        cq.Workplane('XY')
        .workplane(offset=rib_base_z)
        .center(0, y)
        .rect(rib_thickness, rib_height)
        .extrude(rib_length)
    )
    result = result.union(rib)

hole_rows = 3
hole_cols = 4
hole_spacing_x = (trough_length - 2 * wall_thickness) / (hole_cols + 1)
hole_spacing_y = (trough_width - 2 * wall_thickness) / (hole_rows + 1)
result = (
    result.faces('>Z')
    .workplane(offset=0)
    .center(-trough_length/2 + wall_thickness + hole_spacing_x, -trough_width/2 + wall_thickness + hole_spacing_y)
    .rarray(hole_spacing_x, hole_spacing_y, hole_cols, hole_rows)
    .hole(blind_hole_dia, blind_hole_depth)
)

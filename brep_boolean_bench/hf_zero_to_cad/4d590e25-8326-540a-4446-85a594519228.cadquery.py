import cadquery as cq
overall_length = 70
overall_height = 30
wall_thickness = 1
eyelet_diameter = 20
eyelet_wall_thickness = 2
chamfer_dim = 0.4
mount_hole_dia = 4
mount_margin = 5
eyelet_outer_dia = eyelet_diameter + 2 * eyelet_wall_thickness
overlap = 2 * wall_thickness
base_length = overall_length - eyelet_outer_dia + overlap
base_plate = cq.Workplane("XY").box(base_length, overall_height, wall_thickness).translate((base_length/2, overall_height/2, wall_thickness/2))
center_x = base_length - overlap + eyelet_outer_dia/2
cyl_outer = cq.Workplane("XY").cylinder(wall_thickness, eyelet_outer_dia/2, centered=(True, True, False)).translate((center_x, overall_height/2, wall_thickness/2))
solid = base_plate.union(cyl_outer)
solid = solid.edges("|Z").chamfer(chamfer_dim)
inner_hole = cq.Workplane("XY").cylinder(wall_thickness + 0.02, eyelet_diameter/2, centered=(True, True, False)).translate((center_x, overall_height/2, wall_thickness/2))
solid = solid.cut(inner_hole)
hole_positions = [
    (mount_margin, mount_margin),
    (base_length - mount_margin, mount_margin),
    (mount_margin, overall_height - mount_margin),
    (base_length - mount_margin, overall_height - mount_margin),
]
result = solid
for x, y in hole_positions:
    result = result.cut(
        cq.Workplane("XY")
        .cylinder(wall_thickness + 0.02, mount_hole_dia/2, centered=(True, True, False))
        .translate((x, y, wall_thickness/2))
    )

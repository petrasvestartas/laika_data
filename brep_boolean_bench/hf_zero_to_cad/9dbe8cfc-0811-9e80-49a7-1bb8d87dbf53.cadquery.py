import cadquery as cq

base_length = 80
bracket_depth = 30
base_thickness = 8
support_height = 50
wall_thickness = 1.5
fillet_radius = 2
rib_width = 2
rib_depth = bracket_depth - 2 * wall_thickness
rib_height = support_height - 2 * wall_thickness
rib_spacing = 10
num_ribs = int(rib_height // rib_spacing)

base = cq.Workplane("XY").rect(base_length, bracket_depth).extrude(base_thickness)

support = (
    cq.Workplane("YZ", origin=(0, 0, 0))
    .rect(bracket_depth, support_height)
    .extrude(base_thickness)
)

outer = base.union(support)

outer_shell = outer.shell(wall_thickness)

outer_fillet = outer_shell.fillet(fillet_radius)

rib_center_x = wall_thickness - rib_width / 2
rib_center_y = wall_thickness + rib_depth / 2

ribs_combined = None
for i in range(num_ribs):
    z_pos = wall_thickness + i * rib_spacing + rib_height / 2
    rib = (
        cq.Workplane("XY")
        .center(rib_center_x, rib_center_y)
        .rect(rib_width, rib_depth)
        .extrude(rib_height)
        .translate((0, 0, z_pos - rib_height / 2))
    )
    if ribs_combined is None:
        ribs_combined = rib
    else:
        ribs_combined = ribs_combined.union(rib)

if ribs_combined is not None:
    result = outer_fillet.union(ribs_combined)
else:
    result = outer_fillet

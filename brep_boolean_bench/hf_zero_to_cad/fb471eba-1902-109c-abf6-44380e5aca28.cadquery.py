import cadquery as cq

shaft_diameter = 20.0
collar_outer_diameter = 60.0
collar_height = 20.0
pocket_depth = 5.0
pocket_angle = 120.0
pocket_height = 8.0
chamfer_distance = 2.0
mount_hole_diameter = 5.0
mount_hole_spacing = 30.0
mount_hole_offset = 10.0

shaft_radius = shaft_diameter / 2.0
collar_outer_radius = collar_outer_diameter / 2.0
pocket_arc_length = (pocket_angle / 360.0) * (2 * 3.141592653589793 * collar_outer_radius)

base = (
    cq.Workplane("XZ")
    .moveTo(shaft_radius, 0)
    .lineTo(collar_outer_radius, 0)
    .lineTo(collar_outer_radius, collar_height)
    .lineTo(shaft_radius, collar_height)
    .close()
    .revolve()
)

result = base.edges(">Y").chamfer(chamfer_distance)

pocket_solid = (
    cq.Workplane("XZ")
    .moveTo(collar_outer_radius - pocket_depth, (collar_height - pocket_height) / 2.0)
    .lineTo(collar_outer_radius, (collar_height - pocket_height) / 2.0)
    .lineTo(collar_outer_radius, (collar_height + pocket_height) / 2.0)
    .lineTo(collar_outer_radius - pocket_depth, (collar_height + pocket_height) / 2.0)
    .close()
    .revolve()
)

result = result.cut(pocket_solid)

hole_cyl = (
    cq.Workplane("XY")
    .circle(mount_hole_diameter / 2.0)
    .extrude(collar_height * 2)
    .translate((collar_outer_radius - mount_hole_offset, 0, 0))
)

result = result.cut(hole_cyl)

hole_cyl_rot = hole_cyl.rotate((0, 0, 0), (0, 0, 1), 180)
result = result.cut(hole_cyl_rot)

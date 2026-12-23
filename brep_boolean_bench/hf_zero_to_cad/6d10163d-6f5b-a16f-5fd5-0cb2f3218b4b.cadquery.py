
import cadquery as cq

outer_radius = 45.0
inner_radius = 30.0
ring_height = 12.0
wall_thickness = 2.0
relief_radius = 6.0
relief_depth = 1.5
chamfer_size = 0.5
mount_hole_dia = 4.0
num_mount_holes = 4

solid = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, ring_height)
    .lineTo(inner_radius, ring_height)
    .close()
    .revolve()
)

spacer = solid.shell(-wall_thickness)
spacer = spacer.edges().chamfer(chamfer_size)

relief = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(relief_radius)
    .extrude(relief_depth)
    .rotate((0, 0, 0), (0, 1, 0), 90)
    .translate((outer_radius - wall_thickness/2, 0, ring_height/2))
)
spacer = spacer.cut(relief)

hole_radius = (inner_radius + outer_radius) / 2.0
mount_holes = (
    cq.Workplane("XY")
    .center(hole_radius, 0)
    .polarArray(hole_radius, 0, 360, num_mount_holes)
    .circle(mount_hole_dia / 2)
    .extrude(ring_height)
)
spacer = spacer.cut(mount_holes)

result = spacer

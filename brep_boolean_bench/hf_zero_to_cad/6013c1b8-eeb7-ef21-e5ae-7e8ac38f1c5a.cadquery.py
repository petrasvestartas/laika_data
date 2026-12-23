
import cadquery as cq

leaf_length = 80.0
leaf_width = 30.0
leaf_thickness = 6.0
taper_angle = -12.0
hole_diameter = 12.0
fillet_radius = 1.0
chamfer_distance = 0.5
rib_width = 6.0
rib_height = 2.0
rib_margin = 10.0
mount_hole_diameter = 4.0
mount_hole_offset = 8.0

half_length = leaf_length / 2.0
half_width = leaf_width / 2.0
rib_offset = half_width - rib_width / 2.0 - mount_hole_offset

leaf = (
    cq.Workplane("XY")
    .rect(leaf_length, leaf_width)
    .extrude(leaf_thickness, taper=taper_angle)
)

rib1 = (
    leaf.faces("<Z").workplane()
    .rect(leaf_length - 2 * rib_margin, rib_width)
    .translate((0, rib_offset, 0))
    .extrude(rib_height)
)

rib2 = (
    leaf.faces("<Z").workplane()
    .rect(leaf_length - 2 * rib_margin, rib_width)
    .translate((0, -rib_offset, 0))
    .extrude(rib_height)
)

leaf = leaf.union(rib1.union(rib2))

leaf = leaf.faces(">Z").workplane().hole(hole_diameter)

mount_points = [
    (-half_length + mount_hole_offset, -half_width + mount_hole_offset),
    ( half_length - mount_hole_offset, -half_width + mount_hole_offset),
    (-half_length + mount_hole_offset,  half_width - mount_hole_offset),
    ( half_length - mount_hole_offset,  half_width - mount_hole_offset),
]
leaf = leaf.faces(">Z").workplane().pushPoints(mount_points).hole(mount_hole_diameter)

leaf = leaf.edges("|Z").fillet(fillet_radius)
leaf = leaf.edges(">X").chamfer(chamfer_distance)

result = leaf

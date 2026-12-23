
import cadquery as cq

body_length = 70
body_diameter = 40
wall_thickness = 4
entrance_diameter = 30
flange_width = 60
flange_thickness = 8
rib_width = 6
rib_length_margin = 10
rib_count = 6
chamfer_outer = 2
chamfer_inner = 4
mount_hole_diameter = 5
mount_hole_spacing = 30

outer_radius = body_diameter / 2.0
inner_radius = entrance_diameter / 2.0
rib_length = body_length - 2 * rib_length_margin

# Base tube with inner bore
tube = (
    cq.Workplane("XY")
    .sketch()
    .circle(outer_radius)
    .circle(inner_radius)
    .finalize()
    .extrude(body_length)
)

result = (
    tube.faces(">Z")
    .workplane()
    .rect(flange_width, flange_width)
    .extrude(flange_thickness)
)

rib = (
    cq.Workplane("XY")
    .box(wall_thickness, rib_width, rib_length)
    .translate((inner_radius + wall_thickness / 2.0, 0, 0))
)

ribs = rib
for i in range(1, rib_count):
    angle = 360.0 / rib_count * i
    ribs = ribs.union(rib.rotate((0, 0, 0), (0, 0, 1), angle))

result = result.union(ribs)

result = (
    result.faces(">Z")
    .workplane()
    .pushPoints([
        (mount_hole_spacing, mount_hole_spacing),
        (-mount_hole_spacing, mount_hole_spacing),
        (-mount_hole_spacing, -mount_hole_spacing),
        (mount_hole_spacing, -mount_hole_spacing)
    ])
    .hole(mount_hole_diameter)
)

# Chamfer outer edge first
result = result.faces("<Z").edges().first().chamfer(chamfer_outer)
# Chamfer inner edge
result = result.faces("<Z").edges().last().chamfer(chamfer_inner)

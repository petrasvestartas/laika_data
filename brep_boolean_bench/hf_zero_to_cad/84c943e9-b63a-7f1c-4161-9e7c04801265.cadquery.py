import cadquery as cq

outer_diameter = 80.0
block_length = 60.0
wall_thickness = 5.0
bearing_cavity_diameter = 40.0
bearing_cavity_length = 30.0
mount_hole_diameter = 8.0
mount_hole_spacing = 50.0
rib_thickness = 4.0
rib_height = 8.0
rib_spacing = 20.0
fillet_radius = 1.5

inner_diameter = outer_diameter - 2 * wall_thickness
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(block_length)
inner_cyl = cq.Workplane("XY").circle(inner_diameter / 2).extrude(block_length)
shell = outer_cyl.cut(inner_cyl)

bearing_cavity = cq.Workplane("XY").circle(bearing_cavity_diameter / 2).extrude(bearing_cavity_length)
offset_z = (block_length - bearing_cavity_length) / 2
shell = shell.cut(bearing_cavity.translate((0, 0, offset_z)))

hole_positions = [
    (-mount_hole_spacing / 2, -mount_hole_spacing / 2),
    (mount_hole_spacing / 2, -mount_hole_spacing / 2),
    (-mount_hole_spacing / 2, mount_hole_spacing / 2),
    (mount_hole_spacing / 2, mount_hole_spacing / 2),
]
for pos in hole_positions:
    shell = shell.faces(">Z").workplane().pushPoints([pos]).hole(mount_hole_diameter)

shell = shell.edges("|Z").fillet(fillet_radius)

num_ribs = int(block_length / rib_spacing) + 1
shell = (
    shell.faces(">Z")
    .workplane()
    .rarray(rib_spacing, 0, num_ribs, 1, center=True)
    .rect(rib_thickness, rib_height)
    .cutBlind(-rib_thickness)
)

result = shell
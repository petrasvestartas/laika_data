import cadquery as cq

conduit_length = 80.0
outer_diameter = 30.0
wall_thickness = 2.0
chamfer_distance = 1.5
rib_height = 4.0
rib_width = 6.0
rib_spacing = 12.0
mount_hole_diameter = 4.0

outer_radius = outer_diameter / 2.0
inner_radius = outer_radius - wall_thickness

# Base cylindrical shell
outer_cylinder = cq.Workplane("XY").circle(outer_radius).extrude(conduit_length)
inner_cylinder = cq.Workplane("XY").circle(inner_radius).extrude(conduit_length)
shell = outer_cylinder.cut(inner_cylinder)

# Add ribs on outer surface with slight penetration for robust union
rib_length = conduit_length - 2 * rib_spacing
rib_box = (
    cq.Workplane("XY")
    .box(rib_height, rib_width, rib_length, centered=(False, True, True))
    .translate((outer_radius - 0.5, 0, -rib_length/2))
)
rib1 = rib_box.translate((0, 0, -rib_spacing/2))
rib2 = rib_box.translate((0, 0, rib_spacing/2))
shell_with_ribs = shell.union(rib1).union(rib2).combine()

# Add mounting holes on side face >X
shell_with_holes = (
    shell_with_ribs
    .faces(">X")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(0, conduit_length/4), (0, -conduit_length/4)])
    .hole(mount_hole_diameter)
)

# Apply chamfer on inlet edge (start face <Z)
result = (
    shell_with_holes
    .faces("<Z")
    .edges()
    .chamfer(chamfer_distance)
)

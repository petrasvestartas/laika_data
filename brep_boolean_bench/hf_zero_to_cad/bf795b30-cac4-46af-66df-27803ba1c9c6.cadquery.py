import cadquery as cq

housing_length = 80
housing_width = 50
housing_height = 30
wall_thickness = 4
socket_diameter = 20
socket_depth = 12
fillet_radius = 2
mount_hole_diameter = 5
mount_hole_spacing = 40
rib_height = 5
rib_thickness = 3

# Base solid and hollow shell
result = (
    cq.Workplane("XY")
    .rect(housing_length, housing_width)
    .extrude(housing_height)
    .shell(-wall_thickness)
    .faces(">Z")
    .edges()
    .fillet(fillet_radius)
    .faces("<Y")
    .workplane()
    .circle(socket_diameter / 2)
    .cutBlind(-socket_depth)
    .faces(">Z")
    .workplane()
    .pushPoints([(-mount_hole_spacing / 2, 0), (mount_hole_spacing / 2, 0)])
    .hole(mount_hole_diameter)
    .faces("<Y")
    .workplane(offset=-wall_thickness)
    .rect(rib_thickness, housing_length - 2 * wall_thickness)
    .extrude(rib_height)
)

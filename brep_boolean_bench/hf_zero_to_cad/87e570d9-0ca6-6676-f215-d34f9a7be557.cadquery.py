import cadquery as cq

jaw_width = 70.0
jaw_height = 30.0
jaw_thickness = 12.0
rib_width = 20.0
rib_height = 8.0
rib_thickness = 4.0
pocket_width = 50.0
pocket_height = 4.0
pocket_depth = 6.0
hole_diameter = 5.0
hole_spacing = 20.0
clearance_edge = 4.0
chamfer_size = 1.0
fillet_radius = 0.5

base = (
    cq.Workplane("XY")
    .rect(jaw_width, jaw_height)
    .extrude(jaw_thickness)
)

rib = (
    cq.Workplane("XY")
    .center(0, jaw_height/2 - rib_height/2)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

jaw = base.union(rib)

num_internal = 2
spacing = jaw_width / (num_internal + 1)
for i in range(num_internal):
    x_off = -jaw_width/2 + (i + 1) * spacing
    internal = (
        cq.Workplane("YZ")
        .center(x_off, 0)
        .rect(rib_thickness, jaw_height - 5)
        .extrude(jaw_thickness - rib_thickness)
    )
    jaw = jaw.union(internal)

pocket = (
    cq.Workplane("XY")
    .center(0, jaw_height/2 - pocket_height/2 - clearance_edge)
    .rect(pocket_width, pocket_height)
    .extrude(-pocket_depth)
)

jaw = jaw.cut(pocket)

first_x = -hole_spacing
for i in range(3):
    x = first_x + i * hole_spacing
    jaw = (
        jaw.faces(">Z").workplane()
        .center(x, 0)
        .hole(hole_diameter)
    )

jaw = jaw.edges("|Z").chamfer(chamfer_size)

jaw = jaw.faces("<Z").edges().fillet(fillet_radius)

result = jaw
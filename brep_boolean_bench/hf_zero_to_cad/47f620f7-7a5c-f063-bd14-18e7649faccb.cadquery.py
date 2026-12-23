import cadquery as cq

leaf_length = 45
leaf_thickness = 5
curvature_radius = 20
base_width = 30
base_thickness = 5
base_height = 12
screw_diameter = 4
tap_depth = 10
chamfer = 0.5
rib_width = 4
rib_thickness = 2
rib_length = base_thickness - 2*chamfer

leaf = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(leaf_thickness, 0)
    .lineTo(leaf_thickness, leaf_length - curvature_radius)
    .threePointArc((leaf_thickness + curvature_radius, leaf_length - curvature_radius), (leaf_thickness + curvature_radius, leaf_length))
    .lineTo(0, leaf_length)
    .close()
    .revolve()
)

base = (
    cq.Workplane("XY")
    .box(base_width, base_thickness, base_height)
    .translate((leaf_thickness, 0, base_height/2))
)

result = leaf.union(base)

result = result.faces(">X").workplane().hole(screw_diameter, depth=tap_depth)
result = result.edges("|Z").chamfer(chamfer)

rib = (
    result.faces(">Z")
    .workplane(offset=-rib_thickness/2)
    .pushPoints([(-base_width/4, 0), (base_width/4, 0)])
    .rect(rib_width, rib_length)
    .extrude(rib_thickness)
)

result = result.union(rib)

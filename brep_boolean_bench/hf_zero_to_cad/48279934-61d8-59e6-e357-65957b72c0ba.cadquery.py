import cadquery as cq

leaf_length = 70.0
leaf_width = 30.0
leaf_thickness = 5.0
slot_length = 12.0
slot_width = leaf_thickness * 0.8
fillet_radius = 1.0
chamfer_distance = 0.5
hole_diameter = 4.0
hole_spacing = 40.0
rib_height = 2.0
rib_width = leaf_width * 0.4
counterbore_diameter = 6.0
counterbore_depth = leaf_thickness / 2

# Base leaf solid
leaf = (
    cq.Workplane("XY")
    .rect(leaf_length, leaf_width)
    .extrude(leaf_thickness)
)
# Mounting holes
leaf = (
    leaf.faces(">Z").workplane()
    .pushPoints([(-hole_spacing/2, 0), (hole_spacing/2, 0)])
    .hole(hole_diameter)
)
# Latch slot centered
leaf = (
    leaf.faces(">Z").workplane()
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-leaf_thickness)
)
# Fillet vertical edges of slot (and other vertical edges)
leaf = leaf.edges("|Z").fillet(fillet_radius)
# Chamfer outer perimeter edges
leaf = leaf.edges().chamfer(chamfer_distance)
# Reinforcing rib on back side
rib = (
    cq.Workplane("XY")
    .rect(leaf_length * 0.9, rib_width)
    .extrude(rib_height)
    .translate((0, 0, -rib_height))
)
leaf = leaf.union(rib)
# Central counterbore hole for bolt head
leaf = (
    leaf.faces(">Z").workplane()
    .center(0, 0)
    .cboreHole(hole_diameter, counterbore_diameter, counterbore_depth, leaf_thickness)
)
result = leaf
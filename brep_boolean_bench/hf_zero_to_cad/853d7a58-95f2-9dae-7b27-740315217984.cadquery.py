import cadquery as cq

flange_width = 80.0
flange_height = 50.0
flange_thickness = 8.0
rib_diameter = 30.0
rib_height = 6.0
slot_width = 12.0
slot_length = 30.0
hole_diameter = 5.0
hole_spacing = 25.0
countersink_diameter = 8.5
countersink_angle = 82
edge_chamfer = 1.5

# Base flange with chamfered outer edges
base = (
    cq.Workplane("XY")
    .rect(flange_width, flange_height, centered=True)
    .extrude(flange_thickness)
    .edges()
    .chamfer(edge_chamfer)
)

# Central cylindrical rib on top face
rib = (
    base.faces("+Z").workplane()
    .circle(rib_diameter / 2)
    .extrude(rib_height)
)

result = base.union(rib)

# Side slot on +X face cutting through entire thickness
slot = (
    result.faces("+X").workplane()
    .rect(slot_width, slot_length, centered=True)
    .cutBlind(- (flange_thickness + rib_height))
)
result = result.cut(slot)

# Pattern of three tapped holes with countersink on top face
result = (
    result.faces("+Z").workplane()
    .rarray(hole_spacing, 0, 3, 1)
    .cskHole(hole_diameter, countersink_diameter, countersink_angle, depth=flange_thickness + rib_height)
)

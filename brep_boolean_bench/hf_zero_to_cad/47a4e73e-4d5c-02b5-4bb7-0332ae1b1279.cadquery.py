import cadquery as cq

# parameters
hub_outer_dia = 80.0
hub_thickness = 15.0
bore_dia = 30.0
oil_groove_width = 3.0
oil_groove_depth = 5.0
balance_hole_dia = 6.0
balance_hole_count = 8
balance_hole_radius = 30.0
chamfer_dist = 1.0
inlet_pocket_width = 12.0
inlet_pocket_height = 8.0
inlet_pocket_depth = 5.0
flange_dia = 60.0
flange_thickness = 2.0

# base hub cylinder
result = (
    cq.Workplane("XY")
    .circle(hub_outer_dia / 2)
    .extrude(hub_thickness)
)

# central bore
result = result.faces(">Z").workplane().hole(bore_dia)

# oil groove - circumferential cut
oil_groove = (
    cq.Workplane("XY")
    .circle(hub_outer_dia / 2 - oil_groove_depth)
    .extrude(oil_groove_width)
    .translate((0, 0, hub_thickness / 2 - oil_groove_width / 2))
)
result = result.cut(oil_groove)

# balance holes patterned around hub
result = (
    result.faces(">Z")
    .workplane()
    .polarArray(radius=balance_hole_radius, count=balance_hole_count, startAngle=0, angle=360)
    .hole(balance_hole_dia)
)

# inlet pocket on side surface (+X)
result = (
    result.faces("+X")
    .workplane()
    .rect(inlet_pocket_width, inlet_pocket_height)
    .cutBlind(-inlet_pocket_depth)
)

# rear flange protrusion
flange = (
    cq.Workplane("XY")
    .circle(flange_dia / 2)
    .extrude(flange_thickness)
    .translate((0, 0, -flange_thickness))
)
result = result.union(flange)

# chamfer outer edge on top face
result = result.faces(">Z").edges().chamfer(chamfer_dist)

assert result.val().isValid()

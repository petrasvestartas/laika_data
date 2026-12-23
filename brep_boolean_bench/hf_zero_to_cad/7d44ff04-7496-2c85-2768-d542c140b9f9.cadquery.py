import cadquery as cq
# dimensions
housing_width = 80.0
housing_height = 50.0
housing_thickness = 8.0
arc_radius = 15.0
inlet_dia = 10.0
outlet_dia = 8.0
port_length = 12.0
chamfer_size = 1.0
rib_height = 30.0
rib_thickness = 4.0
rib_offset = 20.0
# base sketch with line and arc
base = (cq.Workplane("XY")
    .lineTo(housing_width, 0)
    .lineTo(housing_width, housing_height - arc_radius)
    .threePointArc((housing_width - arc_radius, housing_height), (housing_width - 2*arc_radius, housing_height))
    .lineTo(0, housing_height)
    .lineTo(0, 0)
    .close()
    .extrude(housing_thickness)
)
# add interior rib for strength
rib = (cq.Workplane("XY")
    .center(rib_offset + rib_thickness/2, housing_height/2)
    .rect(rib_thickness, rib_height)
    .extrude(housing_thickness)
)
# combine base and rib
part = base.union(rib)
# inlet port on left side
part = (part.faces("<X")
    .workplane()
    .center(housing_height/2, housing_thickness/2)
    .hole(inlet_dia)
)
# outlet ports on right side, two spaced vertically
outlet_spacing = 15.0
for y in [housing_height/2 - outlet_spacing/2, housing_height/2 + outlet_spacing/2]:
    part = (part.faces(">X")
        .workplane()
        .center(y, housing_thickness/2)
        .hole(outlet_dia)
    )
# chamfer outer edges
part = part.edges("|Z").chamfer(chamfer_size)
result = part
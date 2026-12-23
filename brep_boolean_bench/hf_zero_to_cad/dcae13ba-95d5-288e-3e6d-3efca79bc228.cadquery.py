import cadquery as cq

chute_length = 80.0
inlet_radius = 20.0
outlet_radius = 10.0
wall_thickness = 3.0
fillet_radius = 2.0
rib_thickness = 2.0
rib_width = 5.0
rib_height = 8.0
rib_spacing = 20.0

main = (
    cq.Workplane('XZ')
    .moveTo(0, inlet_radius)
    .lineTo(chute_length, outlet_radius)
    .lineTo(chute_length, 0)
    .lineTo(0, 0)
    .close()
    .revolve()
    .shell(-wall_thickness)
    .edges()
    .filter(lambda e: e.geomType() == "CIRCLE")
    .fillet(fillet_radius)
)

rib = (
    cq.Workplane('XZ')
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
    .translate((0, inlet_radius - wall_thickness - rib_thickness/2, 0))
    .rarray(rib_spacing, 0, int(chute_length / rib_spacing) + 1, 1)
)

result = cq.Workplane('XY').add(main).add(rib)

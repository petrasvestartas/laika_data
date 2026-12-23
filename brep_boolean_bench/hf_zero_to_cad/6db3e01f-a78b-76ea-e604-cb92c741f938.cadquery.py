import cadquery as cq

chute_length = 90.0
outer_width = 40.0
outer_height = 30.0
wall_thickness = 2.0
inner_width = outer_width - 2 * wall_thickness
inner_height = outer_height - 2 * wall_thickness

taper_angle = 5.0
fillet_radius = 2.0
chamfer_distance = 1.0
hole_diameter = 5.0
hole_spacing = 30.0
side_notch_width = 10.0
side_notch_height = 5.0

outer = (
    cq.Workplane('YZ')
    .rect(outer_width, outer_height)
    .extrude(chute_length, taper=-taper_angle)
)

outer_chamfered = (
    outer.faces('>X')
    .edges()
    .chamfer(chamfer_distance)
)

inner = (
    cq.Workplane('YZ')
    .rect(inner_width, inner_height)
    .extrude(chute_length, taper=-taper_angle)
)

hollow = outer_chamfered.cut(inner)

pocketed = (
    hollow.faces('>X')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .rect(side_notch_width, side_notch_height)
    .cutBlind(-wall_thickness - 0.5)
)

result = (
    pocketed
    .edges('>Z and |Y')
    .fillet(fillet_radius)
    .faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .rarray(hole_spacing, 0, 2, 1)
    .hole(hole_diameter)
)

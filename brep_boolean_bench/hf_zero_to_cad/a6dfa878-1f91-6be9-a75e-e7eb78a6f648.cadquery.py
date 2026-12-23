import cadquery as cq

beam_length = 80.0
beam_height = 50.0
flange_width = 70.0
flange_thickness = 8.0
web_thickness = 6.0
fillet_radius = 1.5
hole_diameter = 5.0
pocket_depth = 4.0
pocket_width = 30.0
pocket_length = 20.0

half_profile = [
    (0, -beam_height/2),
    (web_thickness/2, -beam_height/2),
    (web_thickness/2, -flange_thickness/2),
    (flange_width/2, -flange_thickness/2),
    (flange_width/2, flange_thickness/2),
    (web_thickness/2, flange_thickness/2),
    (web_thickness/2, beam_height/2),
    (0, beam_height/2)
]

base = (
    cq.Workplane("XY")
    .polyline(half_profile)
    .mirrorY()
    .extrude(beam_length)
)

with_fillet = base.edges("|Z").fillet(fillet_radius)

pocket_cut = (
    cq.Workplane("XY")
    .box(pocket_width, pocket_depth, pocket_length)
    .translate((0, beam_height/2 - pocket_depth/2, 0))
)

pocketed = with_fillet.cut(pocket_cut)

result = (
    pocketed.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .rect(flange_width - 2*web_thickness, flange_thickness - 2*web_thickness)
    .vertices()
    .hole(hole_diameter)
)

import cadquery as cq

base_length = 80.0
base_width = 50.0
base_thickness = 8.0
rib_width = 5.0
rib_height = 12.0
rib_spacing = 12.0
rib_fillet = 1.0
base_fillet = 2.0
base_chamfer = 1.0
hole_diameter = 6.0
hole_margin = 8.0
boss_diameter = 20.0
boss_height = 6.0

num_ribs = int((base_length + rib_spacing) // (rib_width + rib_spacing))

hole_positions = [
    (-base_length/2 + hole_margin, -base_width/2 + hole_margin),
    ( base_length/2 - hole_margin, -base_width/2 + hole_margin),
    (-base_length/2 + hole_margin,  base_width/2 - hole_margin),
    ( base_length/2 - hole_margin,  base_width/2 - hole_margin)
]

result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
    .faces(">Z")
    .workplane()
    .rect(rib_width, base_width)
    .rarray(rib_spacing + rib_width, 0, num_ribs, 1)
    .extrude(rib_height)
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
    .faces(">Z")
    .workplane()
    .circle(boss_diameter/2)
    .extrude(boss_height)
    .faces(">Z")
    .edges()
    .fillet(rib_fillet)
    .edges("|Z")
    .chamfer(base_chamfer)
)

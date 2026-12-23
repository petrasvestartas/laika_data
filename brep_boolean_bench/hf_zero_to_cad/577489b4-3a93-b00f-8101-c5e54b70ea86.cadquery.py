
import cadquery as cq

outer_diameter = 80.0
length = 100.0
wall_thickness = 5.0
cutout_width = 30.0
cutout_height = 20.0
cutout_offset = 30.0
fillet_radius = 2.0

base_cylinder = cq.Workplane('XY').circle(outer_diameter / 2).extrude(length)

hollow_body = base_cylinder.shell(wall_thickness)

cutout = (
    hollow_body
    .faces('+X')
    .workplane()
    .center(0, cutout_offset + cutout_height / 2)
    .rect(cutout_width, cutout_height)
    .cutBlind(-wall_thickness - 0.1)
)

result = cutout.edges("|Z").fillet(fillet_radius)

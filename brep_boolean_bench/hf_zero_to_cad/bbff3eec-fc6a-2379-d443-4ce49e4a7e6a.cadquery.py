import cadquery as cq

base_length = 80.0
base_width = 80.0
base_thickness = 6.0
border_height = 5.0
border_thickness = 4.0
border_radius = 5.0
hole_diameter = 4.0
chamfer_distance = 0.5

hole_positions = [
    (-20.0, 0.0),
    (-10.0, 15.0),
    (-10.0, -15.0),
    (10.0, 10.0),
    (10.0, -10.0),
    (20.0, 0.0),
    (0.0, 20.0),
]

result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges("|Z").fillet(border_radius)
    .faces(">Z")
    .workplane()
    .rect(base_length, base_width)
    .extrude(border_height)
    .edges("|Z").fillet(border_radius)
    .faces(">Z")
    .workplane()
    .rect(base_length - 2 * border_thickness, base_width - 2 * border_thickness)
    .cutBlind(-border_height)
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
    .faces(">Z")
    .edges()
    .chamfer(chamfer_distance)
)

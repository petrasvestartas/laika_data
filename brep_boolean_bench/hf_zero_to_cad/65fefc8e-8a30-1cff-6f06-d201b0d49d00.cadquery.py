import cadquery as cq

# Dimensions (max 100 units)
base_length = 80.0
base_width = 60.0
base_thickness = 5.0
frame_length = 70.0
frame_width = 50.0
frame_height = 8.0
fillet_radius = 1.0
chamfer_dist = 0.5
pocket_length = 60.0
pocket_width = 40.0
pocket_depth = 7.0
hole_diameter = 3.2
hole_margin = 5.0  # distance from outer edge to hole center

half_len = base_length / 2.0
half_wid = base_width / 2.0
offset_along = (base_length / 2.0) - hole_margin

points = [
    ( half_len,  offset_along),
    ( half_len, -offset_along),
    (-half_len,  offset_along),
    (-half_len, -offset_along),
    ( offset_along,  half_wid),
    (-offset_along,  half_wid),
    ( offset_along, -half_wid),
    (-offset_along, -half_wid),
]

result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_thickness, centered=True)
    .faces(">Z").workplane()
    .box(frame_length, frame_width, frame_height, centered=True, combine=True)
    .edges().fillet(fillet_radius)
    .faces(">Z").workplane()
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
    .edges("|Z").chamfer(chamfer_dist)
    .faces("<Z").workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)

import cadquery as cq

outer_diameter = 80.0
inner_diameter = 60.0
base_thickness = 5.0
frame_height = 8.0
recess_depth = 6.0
total_height = base_thickness + frame_height
chamfer_size = 1.0
hole_diameter = 3.0
hole_spacing_x = 20.0
hole_spacing_y = 24.0
hole_positions = [
    (-hole_spacing_x, -hole_spacing_y),
    (-hole_spacing_x, hole_spacing_y),
    (-hole_spacing_x/2, -hole_spacing_y),
    (-hole_spacing_x/2, hole_spacing_y),
    (hole_spacing_x/2, -hole_spacing_y),
    (hole_spacing_x/2, hole_spacing_y),
    (hole_spacing_x, -hole_spacing_y),
    (hole_spacing_x, hole_spacing_y),
]

result = (
    cq.Workplane("XY")
    .polygon(6, outer_diameter)
    .extrude(total_height)
    .faces(">Z")
    .workplane()
    .polygon(6, inner_diameter)
    .cutBlind(-recess_depth)
    .edges("|Z")
    .chamfer(chamfer_size)
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

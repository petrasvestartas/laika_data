import cadquery as cq

# dimensions
base_length = 80.0
base_width = 60.0
base_thickness = 5.0
frame_outer_radius = 30.0
frame_inner_radius = 20.0
frame_height = 12.0
frame_profile_thickness = 2.0
hole_diameter = 3.0
hole_spacing_x = 40.0
hole_spacing_y = 30.0
chamfer_distance = 0.5

# points for clearance holes (grid 2x2)
hole_points = [
    (-hole_spacing_x/2, -hole_spacing_y/2),
    (-hole_spacing_x/2, hole_spacing_y/2),
    (hole_spacing_x/2, -hole_spacing_y/2),
    (hole_spacing_x/2, hole_spacing_y/2),
]

result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges("|Z").chamfer(chamfer_distance)
    .faces(">Z")
    .workplane()
    .moveTo(frame_inner_radius, 0)
    .lineTo(frame_inner_radius, frame_height - frame_profile_thickness)
    .lineTo(frame_outer_radius, frame_height)
    .lineTo(frame_outer_radius, 0)
    .close()
    .revolve(360, combine=True)
    .faces(">Z")
    .workplane()
    .pushPoints(hole_points)
    .hole(hole_diameter)
)

import cadquery as cq

# Dimensions
plate_length = 80.0
plate_width = 80.0
plate_thickness = 6.0
frame_height = 5.0
frame_outer_radius = 30.0
frame_wall_thickness = 4.0
inner_octagon_radius = frame_outer_radius - frame_wall_thickness
chamfer_distance = 0.3
hole_diameter = 3.2
hole_grid_spacing = 30.0

result = (
    cq.Workplane('XY')
    .box(plate_length, plate_width, plate_thickness, centered=(True, True, False))
    # Raised octagonal frame
    .faces('>Z')
    .workplane()
    .polygon(8, frame_outer_radius)
    .extrude(frame_height)
    .faces('>Z')
    .workplane()
    .polygon(8, inner_octagon_radius)
    .cutBlind(-frame_height)
    .edges('|Z').chamfer(chamfer_distance)
    # Grid of nine M3 screw holes through the base plate
    .faces('<Z')
    .workplane()
    .pushPoints([
        (-hole_grid_spacing, -hole_grid_spacing),
        (-hole_grid_spacing, 0),
        (-hole_grid_spacing, hole_grid_spacing),
        (0, -hole_grid_spacing),
        (0, 0),
        (0, hole_grid_spacing),
        (hole_grid_spacing, -hole_grid_spacing),
        (hole_grid_spacing, 0),
        (hole_grid_spacing, hole_grid_spacing),
    ])
    .hole(hole_diameter)
)

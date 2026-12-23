import cadquery as cq

# Dimensions
base_length = 80.0
base_width = 60.0
base_thickness = 5.0

frame_outer_length = 70.0
frame_outer_width = 50.0
frame_height = 8.0
frame_wall_thickness = 4.0

tab_length = 20.0
tab_width = 10.0

hole_diameter = 4.0
hole_count = 5

chamfer_size = 0.5

# Base plate
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges("|Z").chamfer(chamfer_size)
    # Raised frame outer rectangle
    .faces(">Z").workplane()
    .rect(frame_outer_length, frame_outer_width)
    .extrude(frame_height)
    # Side tab attached to negative Y side
    .faces(">Z").workplane()
    .rect(tab_length, tab_width)
    .translate((0, -(frame_outer_width/2 + tab_width/2)))
    .extrude(frame_height, combine=True)
    # Cut inner pocket to form frame walls
    .faces(">Z").workplane()
    .rect(frame_outer_length - 2*frame_wall_thickness,
          frame_outer_width - 2*frame_wall_thickness)
    .cutBlind(-frame_height)
    # Drill evenly spaced holes on top face
    .faces(">Z").workplane()
    .pushPoints([
        (-((frame_outer_length - 2*frame_wall_thickness)/2), 0),
        (-((frame_outer_length - 2*frame_wall_thickness)/2) + (frame_outer_length - 2*frame_wall_thickness)/4, 0),
        (0, 0),
        ((frame_outer_length - 2*frame_wall_thickness)/2 - (frame_outer_length - 2*frame_wall_thickness)/4, 0),
        ((frame_outer_length - 2*frame_wall_thickness)/2, 0)
    ])
    .hole(hole_diameter)
)

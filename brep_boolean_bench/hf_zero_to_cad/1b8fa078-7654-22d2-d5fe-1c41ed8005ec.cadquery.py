import cadquery as cq

# Dimensions
base_width = 80.0
base_depth = 60.0
base_thickness = 5.0
frame_outer_width = 70.0
frame_outer_depth = 50.0
frame_height = 8.0
frame_thickness = 5.0
inner_width = frame_outer_width - 2 * frame_thickness
inner_depth = frame_outer_depth - 2 * frame_thickness
fillet_radius = 2.0
chamfer_size = 0.5
hole_diameter = 4.0
hole_spacing = 20.0
hole_offset_from_edge = 5.0

# Base plate
result = (
    cq.Workplane("XY")
    .box(base_width, base_depth, base_thickness, centered=(True, True, False))
    # Raised rectangular frame
    .faces(">Z")
    .workplane()
    .rect(frame_outer_width, frame_outer_depth)
    .extrude(frame_height, combine=True)
    # Inner pocket to create frame thickness
    .faces(">Z")
    .workplane()
    .rect(inner_width, inner_depth)
    .cutBlind(-(frame_height - 2.0))
    # Fillet interior vertical edges (and outer for safety)
    .edges("|Z")
    .fillet(fillet_radius)
    # Chamfer top outer edges
    .edges(">Z")
    .chamfer(chamfer_size)
    # Screw holes - six evenly spaced along longer sides
    .faces(">Z")
    .workplane(offset=frame_height)  # move to top surface of frame
    .pushPoints([
        (-hole_spacing,  (frame_outer_depth/2 - hole_offset_from_edge)),
        (0.0,           (frame_outer_depth/2 - hole_offset_from_edge)),
        (hole_spacing, (frame_outer_depth/2 - hole_offset_from_edge)),
        (-hole_spacing, -(frame_outer_depth/2 - hole_offset_from_edge)),
        (0.0,           -(frame_outer_depth/2 - hole_offset_from_edge)),
        (hole_spacing, -(frame_outer_depth/2 - hole_offset_from_edge)),
    ])
    .hole(hole_diameter)
)

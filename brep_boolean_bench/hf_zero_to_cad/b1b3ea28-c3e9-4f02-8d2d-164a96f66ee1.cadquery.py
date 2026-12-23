import cadquery as cq
import math

# Dimensions
base_length = 80.0
base_width = 60.0
base_thickness = 6.0
frame_thickness = 4.0
frame_height = 20.0
frame_chamfer = 0.5
base_edge_fillet = 1.5
hole_diameter = 4.0
hole_radius_from_center = 30.0
num_holes = 3
hole_pattern_angle = 360.0 / num_holes

# Base plate
result = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .edges('>Z')
    .fillet(base_edge_fillet)
    # Move to top face for raised curved frame
    .faces('>Z')
    .workplane()
    # Composite sketch: vertical sides and a top semi‑circular arch
    .moveTo(-(base_length - 10) / 2, 0)
    .lineTo(-(base_length - 10) / 2, frame_height)
    .threePointArc(
        (0, frame_height + (base_length - 10) / 2),
        ((base_length - 10) / 2, frame_height)
    )
    .lineTo((base_length - 10) / 2, 0)
    .close()
    .extrude(frame_thickness, combine=False)
    # Chamfer the outer edges of the raised frame
    .edges()
    .chamfer(frame_chamfer)
    # Drill three radially aligned through holes in the raised frame
    .faces('>Z')
    .workplane()
    .pushPoints([
        (
            hole_radius_from_center * math.cos(math.radians(i * hole_pattern_angle)),
            hole_radius_from_center * math.sin(math.radians(i * hole_pattern_angle))
        )
        for i in range(num_holes)
    ])
    .hole(hole_diameter)
)

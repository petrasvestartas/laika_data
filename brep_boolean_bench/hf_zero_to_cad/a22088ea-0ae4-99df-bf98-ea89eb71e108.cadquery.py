import cadquery as cq
import math

# dimensions
base_length = 80.0
base_width = 80.0
base_thickness = 5.0
frame_outer = 70.0
frame_inner = 50.0
frame_height = 10.0
hole_circle_radius = 30.0
hole_diameter = 4.0
hole_count = 8
chamfer_distance = 0.5
rib_thickness = 4.0
rib_height = base_thickness + 2.0

# precompute hole positions
hole_positions = [
    (
        hole_circle_radius * math.cos(math.radians(angle)),
        hole_circle_radius * math.sin(math.radians(angle))
    )
    for angle in [i * 360.0 / hole_count for i in range(hole_count)]
]

result = (
    cq.Workplane('XY')
    .box(base_length, base_width, base_thickness, centered=(True, True, False))
    .faces('>Z')
    .workplane()
    .rect(frame_outer, frame_outer)
    .extrude(frame_height)
    .faces('>Z')
    .workplane()
    .rect(frame_inner, frame_inner)
    .cutBlind(-frame_height)
    .faces('<Z')
    .workplane()
    .pushPoints([
        (frame_outer/2 - rib_thickness/2, frame_outer/2 - rib_thickness/2),
        (-frame_outer/2 + rib_thickness/2, frame_outer/2 - rib_thickness/2),
        (frame_outer/2 - rib_thickness/2, -frame_outer/2 + rib_thickness/2),
        (-frame_outer/2 + rib_thickness/2, -frame_outer/2 + rib_thickness/2),
    ])
    .rect(rib_thickness, rib_thickness)
    .extrude(rib_height)
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
    .edges('|Z')
    .chamfer(chamfer_distance)
)

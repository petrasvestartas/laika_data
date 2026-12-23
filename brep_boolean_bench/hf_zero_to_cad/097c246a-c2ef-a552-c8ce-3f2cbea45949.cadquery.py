import cadquery as cq

# Dimensions
base_size = 80.0
base_thickness = 8.0
frame_outer = 70.0
frame_inner = 50.0
frame_height = 12.0
hole_dia = 5.0
hole_depth = base_thickness + frame_height
chamfer_dist = 1.0
revolve_radius = 10.0
revolve_wall = 5.0
revolve_profile_height = 20.0

# Base plate with raised square frame and chamfer on outer vertical edges
base = (
    cq.Workplane('XY')
    .box(base_size, base_size, base_thickness, centered=(True, True, False))
    .faces('>Z')
    .workplane()
    .rect(frame_outer, frame_outer)
    .extrude(frame_height)
    .faces('>Z')
    .workplane()
    .rect(frame_inner, frame_inner)
    .cutBlind(-frame_height)
    .edges('|Z')
    .chamfer(chamfer_dist)
)

# Revolved cylindrical hub attached to top surface (solid with wall thickness)
revolve_body = (
    cq.Workplane('XZ')
    .moveTo(revolve_radius, 0)
    .lineTo(revolve_radius + revolve_wall, 0)
    .lineTo(revolve_radius + revolve_wall, revolve_profile_height)
    .lineTo(revolve_radius, revolve_profile_height)
    .close()
    .revolve(360)
    .translate((0, 0, base_thickness))
)

combined = base.union(revolve_body)

offset = (frame_outer / 2) - 10.0
hole_positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset,  offset),
    (-offset, -offset),
]
combined = (
    combined
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_dia, depth=hole_depth)
)

result = combined

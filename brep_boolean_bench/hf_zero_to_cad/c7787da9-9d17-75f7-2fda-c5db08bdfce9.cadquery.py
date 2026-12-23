import cadquery as cq
import math

# Parameters
rail_width = 80.0  # X dimension
rail_height = 20.0  # Z dimension
rail_length = 100.0  # Y dimension

groove_width = 30.0
groove_depth = 6.0
groove_side_angle = 45.0  # degrees, half-angle of dovetail sides

chamfer_distance = 2.0

hole_diameter = 5.0
hole_spacing = 50.0
hole_offset_from_edge = 10.0

# Derived dimension for dovetail side extension
half_angle_rad = math.radians(groove_side_angle)
side_extension = groove_depth / math.tan(half_angle_rad)

# Base rail extrusion (rectangle profile extruded along Y)
result = (
    cq.Workplane("XZ")
    .rect(rail_width, rail_height)
    .extrude(rail_length)
)

# Dovetail groove cut on bottom face (<Z)
points = [
    (-groove_width/2, 0),
    (-groove_width/2 - side_extension, -groove_depth),
    ( groove_width/2 + side_extension, -groove_depth),
    ( groove_width/2, 0)
]
wp = result.faces("<Z").workplane()
wp = wp.moveTo(points[0][0], points[0][1])
for pt in points[1:]:
    wp = wp.lineTo(pt[0], pt[1])
wp = wp.close()
result = wp.cutBlind(groove_depth)

# Chamfer on forward end (>Y)
result = result.faces(">Y").edges().chamfer(chamfer_distance)

# Mounting holes on left side (<X)
hole_positions_left = [
    (hole_offset_from_edge, -hole_spacing/2),
    (hole_offset_from_edge, hole_spacing/2)
]
result = (
    result
    .faces("<X")
    .workplane()
    .pushPoints(hole_positions_left)
    .hole(hole_diameter)
)

# Mounting holes on right side (>X)
hole_positions_right = [
    (rail_width - hole_offset_from_edge, -hole_spacing/2),
    (rail_width - hole_offset_from_edge, hole_spacing/2)
]
result = (
    result
    .faces(">X")
    .workplane()
    .pushPoints(hole_positions_right)
    .hole(hole_diameter)
)

# Reinforcing rib on top face (>Z)
rib_width = 10.0
rib_height = 5.0
rib_length = rail_length - 20.0
result = (
    result
    .faces(">Z")
    .workplane()
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)

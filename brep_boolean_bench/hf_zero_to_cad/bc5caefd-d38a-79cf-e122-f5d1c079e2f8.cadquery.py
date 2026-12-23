import cadquery as cq
import math

# Parameters
side_length = 70.0
base_thickness = 6.0
skirt_height = 12.0
skirt_thickness = 4.0
hole_diameter = 4.0
hole_pitch = 5.0
chamfer_size = 0.5
cut_depth = skirt_height - 0.2

# Derived dimensions
base_radius = side_length / math.sqrt(3)
outer_radius = base_radius + skirt_thickness
corner_angles_deg = [0, 120, 240]

# Compute hole positions (three per corner along radial direction)
hole_positions = []
for ang in corner_angles_deg:
    rad = math.radians(ang)
    ux = math.cos(rad)
    uy = math.sin(rad)
    base_dist = base_radius + skirt_thickness/2
    for offset in (-hole_pitch, 0.0, hole_pitch):
        dist = base_dist + offset
        x = ux * dist
        y = uy * dist
        hole_positions.append((x, y))

result = (
    cq.Workplane('XY')
    .polygon(3, base_radius)
    .extrude(base_thickness + skirt_height)
    .faces('>Z')
    .workplane()
    .polygon(3, outer_radius)
    .extrude(skirt_height)
    .faces('>Z')
    .workplane()
    .polygon(3, base_radius)
    .cutBlind(-cut_depth)
    .faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
    .edges('<Z')
    .first()
    .chamfer(chamfer_size)
)

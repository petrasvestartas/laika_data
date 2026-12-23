import cadquery as cq
import math

# Dimensions (max 100 units)
outer_radius = 40.0
hub_radius = 12.0
disc_thickness = 8.0
friction_thickness = 2.0
hub_height = 6.0
mount_hole_dia = 4.0
mount_hole_count = 4
mount_hole_radius = 18.0
chamfer_dist = 1.0
pad_width = outer_radius * 0.6
pad_height = outer_radius * 2.0

# Half-disc base profile (flat side at X=0, curved side +X)
half_disc = (
    cq.Workplane("XY")
    .moveTo(0, -outer_radius)
    .lineTo(0, outer_radius)
    .threePointArc((outer_radius, 0), (0, -outer_radius))
    .close()
    .extrude(disc_thickness)
)

# Friction pad on flat side (<X face)
friction_pad = (
    half_disc.faces("<X").workplane()
    .rect(pad_width, pad_height)
    .extrude(friction_thickness)
)

# Hub cylinder placed on top face of disc (+Z)
hub = (
    half_disc.faces(">Z").workplane()
    .circle(hub_radius)
    .extrude(hub_height)
)

# Combine disc, pad, and hub
combined = half_disc.union(friction_pad).union(hub)

# Mounting holes through hub and disc (pattern on top face)
hole_pattern = []
for i in range(mount_hole_count):
    angle = i * 360.0 / mount_hole_count
    x = mount_hole_radius * math.cos(math.radians(angle))
    y = mount_hole_radius * math.sin(math.radians(angle))
    hole_pattern.append((x, y))

combined = (
    combined.faces(">Z").workplane()
    .pushPoints(hole_pattern)
    .hole(mount_hole_dia)
)

# Chamfer outer curved edge (>X)
result = combined.edges(">X").chamfer(chamfer_dist)

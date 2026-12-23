import cadquery as cq
import math

# Parameters
center_radius = 30.0
wall_thickness = 2.0
inner_radius = center_radius - wall_thickness / 2
outer_radius = center_radius + wall_thickness / 2
lip_height = 3.0
lip_chamfer = 0.5
countersink_diameter = 4.0
countersink_angle = 82.0
countersink_depth = (countersink_diameter / 2) / math.tan(math.radians(countersink_angle / 2))
revolve_angle = 90

# Base elbow profile (quarter torus segment)
base_profile = (
    cq.Workplane("XZ")
    .moveTo(inner_radius, -outer_radius)
    .lineTo(outer_radius, -outer_radius)
    .lineTo(outer_radius, outer_radius)
    .lineTo(inner_radius, outer_radius)
    .close()
)
base_elbow = base_profile.revolve(revolve_angle)

# Lip profile adding rolled lip outward
lip_profile = (
    cq.Workplane("XZ")
    .moveTo(outer_radius, -outer_radius)
    .lineTo(outer_radius + lip_height, -outer_radius)
    .lineTo(outer_radius + lip_height, outer_radius)
    .lineTo(outer_radius, outer_radius)
    .close()
)
lip_elbow = lip_profile.revolve(revolve_angle)

# Union base elbow with lip
combined = base_elbow.union(lip_elbow)

# Chamfer outer lip edge for safety
combined = combined.edges(">X").chamfer(lip_chamfer)

# Countersunk hole on outer lip face
result = combined.faces(">X").cskHole(countersink_diameter, countersink_depth, countersink_angle)

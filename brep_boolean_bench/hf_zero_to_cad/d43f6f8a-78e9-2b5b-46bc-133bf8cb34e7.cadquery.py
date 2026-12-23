import cadquery as cq
import math

# Parameters
cap_diameter = 80.0
cap_height = 20.0
rim_thickness = 4.0
dome_radius = 30.0
fillet_radius = 0.3
mounting_hole_dia = 5.0
mounting_hole_count = 4
mounting_hole_offset = 30.0
rib_radius = rim_thickness / 2.0
rib_height = cap_height - dome_radius
vent_width = 10.0
vent_height = 4.0
vent_offset = 0.5
vent_depth = vent_offset

# Base profile for revolve (XZ plane)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(rim_thickness, 0)
    .lineTo(rim_thickness, cap_height - dome_radius)
    .radiusArc((rim_thickness + dome_radius, cap_height), dome_radius)
    .lineTo(0, cap_height)
    .close()
)

# Revolve to create axisymmetric cap
result = profile.revolve(360)

# Fillet around bottom rim edge (edges at minimum Z)
result = result.edges("<Z").fillet(fillet_radius)

# Internal rib for stiffness
rib = cq.Workplane("XY").circle(rib_radius).extrude(rib_height)
result = result.union(rib)

# Mounting holes pattern on top face
hole_points = [
    (
        mounting_hole_offset * math.cos(math.radians(i * 360.0 / mounting_hole_count)),
        mounting_hole_offset * math.sin(math.radians(i * 360.0 / mounting_hole_count)),
    )
    for i in range(mounting_hole_count)
]
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(hole_points)
    .hole(mounting_hole_dia)
)

# Vent slot on +X side
outer_radius = rim_thickness + dome_radius
result = (
    result
    .faces(">X")
    .workplane()
    .center(outer_radius - vent_offset, 0)
    .rect(vent_width, vent_height)
    .cutBlind(-vent_depth)
)

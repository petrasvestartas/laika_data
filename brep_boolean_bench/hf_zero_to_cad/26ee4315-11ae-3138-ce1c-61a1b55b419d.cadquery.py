import cadquery as cq

# Parameters
max_dimension = 100.0
disc_diameter = 80.0
disc_thickness = 8.0
hub_diameter = 30.0
shaft_hole_diameter = 12.0
hole_diameter = 6.0
radial_hole_rings = 3
holes_per_ring = [6, 12, 18]
fillet_radius = 2.0
chamfer_distance = 0.5

# Derived dimensions
outer_radius = disc_diameter / 2.0
hub_radius = hub_diameter / 2.0
radial_clearance = (outer_radius - hub_radius - hole_diameter) / (radial_hole_rings + 1)

# Base disc
result = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(disc_thickness)
)

# Central shaft bore
result = result.faces(">Z").workplane().hole(shaft_hole_diameter)

# Patterned weight‑reduction holes
for ring_index in range(radial_hole_rings):
    ring_radius = hub_radius + (ring_index + 1) * radial_clearance
    hole_count = holes_per_ring[ring_index]
    result = (
        result
        .faces(">Z")
        .workplane()
        .polarArray(radius=ring_radius, startAngle=0, angle=360, count=hole_count, fill=False)
        .hole(hole_diameter)
    )

# Peripheral fillet on outer side edge
result = result.edges("|Z").fillet(fillet_radius)

# Small chamfer on outer top edge for deburring
result = result.edges(">Z").chamfer(chamfer_distance)

import cadquery as cq

# Parameters
cap_outer_radius = 30.0
cap_inner_radius = 12.0
wall_thickness = 3.0
cap_height = 20.0
top_fillet_radius = 1.5
small_fillet_radius = 0.8
clip_extension = 8.0
clip_thickness = 4.0
clip_height = 12.0
clip_angle_deg = 45.0
clip_offset_z = 6.0
clip_overlap = 0.2

# Create valve cap profile and revolve
cap_profile = (
    cq.Workplane("XZ")
    .moveTo(cap_inner_radius, 0)
    .lineTo(cap_outer_radius, 0)
    .lineTo(cap_outer_radius, cap_height - top_fillet_radius)
    .threePointArc((cap_outer_radius - top_fillet_radius, cap_height), (cap_inner_radius + wall_thickness, cap_height))
    .lineTo(cap_inner_radius + wall_thickness, 0)
    .close()
)

cap_solid = cap_profile.revolve()

# External snap‑fit clip with slight overlap for fusion and filleted vertical edges
clip = (
    cq.Workplane("XY")
    .box(clip_extension, clip_thickness, clip_height)
    .translate((cap_outer_radius - clip_overlap + clip_extension / 2.0, 0, clip_offset_z + clip_height / 2.0))
    .rotate((0, 0, 0), (0, 0, 1), clip_angle_deg)
)

clip_fillet = clip.edges("|Z").fillet(small_fillet_radius)

result = cap_solid.union(clip_fillet)

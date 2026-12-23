import cadquery as cq

# Parameters
outer_radius = 45.0
shell_thickness = 5.0
base_thickness = 3.0
snap_ridge_width = 4.0
ridge_height = 2.5
hole_diameter = 5.0
num_holes = 6
hole_pattern_radius = outer_radius - shell_thickness - base_thickness/2.0

# Outer solid hemisphere
full_sphere = cq.Workplane("XY").sphere(outer_radius)
cut_box = cq.Workplane("XY").box(2*outer_radius, 2*outer_radius, outer_radius, centered=(True, True, False))
outer_hemisphere = full_sphere.cut(cut_box)
# Inner cavity hemisphere
inner_sphere = cq.Workplane("XY").sphere(outer_radius - shell_thickness)
inner_hemisphere = inner_sphere.cut(cut_box)
# Thin-walled dome
thin_dome = outer_hemisphere.cut(inner_hemisphere)
# Base disc for mounting
base_disc = (
    cq.Workplane("XY")
    .circle(outer_radius - shell_thickness)
    .extrude(base_thickness)
    .translate((0, 0, -base_thickness))
)
combined = thin_dome.union(base_disc)
# Snap‑fit ridge intersecting the thin wall
inner_ridge_radius = outer_radius - snap_ridge_width/2.0
outer_ridge_radius = outer_radius + snap_ridge_width/2.0
ridge_profile = (
    cq.Workplane("XZ")
    .moveTo(inner_ridge_radius, 0)
    .lineTo(outer_ridge_radius, 0)
    .lineTo(outer_ridge_radius, ridge_height)
    .lineTo(inner_ridge_radius, ridge_height)
    .close()
    .revolve(360, (0, 0, 1))
)
combined = combined.union(ridge_profile)
# Mounting holes around the base disc
combined = (
    combined.faces(">Z")
    .workplane()
    .rarray(hole_pattern_radius, 0, num_holes, 1)
    .hole(hole_diameter)
)
result = combined

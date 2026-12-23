import cadquery as cq

# Parameters
length = 80.0
outer_radius = 25.0
inner_radius = 10.0
housing_thickness = 12.0
split_gap = 0.5
chamfer_size = 0.5

# Control points for outer spline (excluding first point at (0, outer_radius))
outer_pts = [
    (length * 0.3, outer_radius * 1.2),
    (length * 0.6, outer_radius * 0.8),
    (length, outer_radius),
]

# Create profile with outer spline and inner straight line, then close
profile = (
    cq.Workplane("XY")
    .moveTo(0, outer_radius)
    .spline(outer_pts)
    .lineTo(length, inner_radius)
    .lineTo(0, inner_radius)
    .close()
)

# Extrude profile to form housing
solid = profile.extrude(housing_thickness)

# Chamfer outer vertical edges (parallel to Z) for safety
solid = solid.edges("|Z").chamfer(chamfer_size)

# Split housing along Y=0 plane using an XZ-oriented workplane
splitter = cq.Workplane("XZ").add(solid)

bottom_half = splitter.split(keepBottom=True).translate((0, -split_gap / 2, 0))
top_half = splitter.split(keepTop=True).translate((0, split_gap / 2, 0))

result = bottom_half.union(top_half)

import cadquery as cq

# Parameters
base_size = 50.0  # square side length
base_thickness = 8.0
top_diameter = 30.0
total_height = 80.0
num_steps = 5
hole_diameter = 6.0
hole_offset = 15.0
chamfer_distance = 1.5

# Compute step height for loft transition
step_height = (total_height - base_thickness) / float(num_steps)

# Base solid (square plate)
base = (
    cq.Workplane("XY")
    .box(base_size, base_size, base_thickness, centered=(True, True, False))
)

# Create lofted side walls blending square to circle
loft_builder = cq.Workplane("XY")
# Initial square profile at base top
loft_builder = loft_builder.workplane(offset=base_thickness).rect(base_size, base_size)

# Intermediate scaling profiles (square gradually shrinking)
for i in range(1, num_steps):
    t = i / float(num_steps)
    size = base_size * (1 - t) + top_diameter * t
    loft_builder = loft_builder.workplane(offset=base_thickness + i * step_height).rect(size, size)

# Final circular top profile
loft_builder = loft_builder.workplane(offset=total_height).circle(top_diameter / 2.0)

# Loft the profiles into a solid, combine=True merges successive sections
side_body = loft_builder.loft(combine=True)

# Apply chamfer to the top edge for safety
side_body = side_body.faces(">Z").edges().chamfer(chamfer_distance)

# Add mounting holes on the base plate (four holes in a square pattern)
holes = (
    base.faces("<Z").workplane()
    .pushPoints([
        (-hole_offset, -hole_offset),
        (hole_offset, -hole_offset),
        (hole_offset, hole_offset),
        (-hole_offset, hole_offset),
    ])
    .hole(hole_diameter)
)

# Combine base with side walls (subtract holes from base, then fuse)
result = base.union(side_body).cut(holes)

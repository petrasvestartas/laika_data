import cadquery as cq

# Parameters
outer_diameter = 80.0
reduced_diameter = 50.0
wall_thickness = 2.0
pipe_length = 70.0
reduced_section_length = 30.0
screw_hole_diameter = 5.0
chamfer_length = 1.0

# Derived radii
outer_radius = outer_diameter / 2.0
reduced_radius = reduced_diameter / 2.0
hole_center_radius = outer_radius - wall_thickness / 2.0

# Base outer cylinder
base = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(pipe_length)
)

# Thin-walled shell
thin_shell = base.shell(-wall_thickness)

# Reduced diameter section, also thin-walled
reduced_section = (
    cq.Workplane("XY")
    .circle(reduced_radius)
    .extrude(reduced_section_length)
    .translate((0, 0, pipe_length - reduced_section_length))
    .shell(-wall_thickness)
)

# Combine main and reduced sections
combined = thin_shell.union(reduced_section)

# Create radial screw holes as cylinders cutting through the wall
hole_cylinder = (
    cq.Workplane("YZ")
    .circle(screw_hole_diameter / 2.0)
    .extrude(wall_thickness * 2.0)
)

hole1 = hole_cylinder.translate((hole_center_radius, 0, pipe_length / 2.0))
hole2 = hole_cylinder.translate((-hole_center_radius, 0, pipe_length / 2.0))
holes = hole1.union(hole2)

# Cut holes and add chamfer on top rim
result = (
    combined
    .cut(holes)
    .edges(">Z")
    .chamfer(chamfer_length)
)

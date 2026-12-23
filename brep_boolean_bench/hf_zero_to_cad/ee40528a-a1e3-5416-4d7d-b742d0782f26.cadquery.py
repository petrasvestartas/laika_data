import cadquery as cq

# Parameters
base_radius = 20.0
base_thickness = 5.0
base_chamfer = 2.0
spring_height = 40.0
outer_bottom_radius = 25.0
outer_top_radius = 15.0
wall_thickness = 2.0
central_hole_diameter = 6.0
clip_width = 4.0
clip_depth = 3.0
edge_fillet_radius = 1.0

# Base plate with chamfer on outer rim
base = (
    cq.Workplane("XY")
    .circle(base_radius)
    .extrude(base_thickness)
    .edges()
    .chamfer(base_chamfer)
)

# Conical spring profile (XZ plane)
profile = (
    cq.Workplane("XZ")
    .moveTo(outer_bottom_radius, base_thickness)
    .lineTo(outer_bottom_radius, base_thickness + spring_height)
    .lineTo(outer_top_radius, base_thickness + spring_height)
    .lineTo(outer_top_radius, base_thickness)
    .close()
)

spring = (
    profile
    .revolve()
    .shell(-wall_thickness)
)

assembly = base.union(spring)

# Central through hole
hole = (
    cq.Workplane("XY")
    .circle(central_hole_diameter / 2)
    .extrude(base_thickness + spring_height + 10)
)
assembly = assembly.cut(hole)

# Clip notch cut into outer wall at mid height
clip_box = (
    cq.Workplane("XY")
    .center(outer_bottom_radius - wall_thickness / 2, 0)
    .rect(clip_width, wall_thickness * 1.5)
    .extrude(clip_depth)
    .translate((0, 0, base_thickness + spring_height / 2 - clip_depth / 2))
)
assembly = assembly.cut(clip_box)

# Small fillet on spring outer vertical edges (optional, guarded)
try:
    assembly = assembly.edges("|Z").fillet(edge_fillet_radius)
except Exception:
    pass

result = assembly
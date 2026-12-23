import cadquery as cq

# Parameters
outer_radius = 30
lip_height = 5
wall_thickness = 2
cap_height = 20
chamfer = 0.5
inner_radius = 20
thread_diameter = 15
thread_length = 10
rib_thickness = wall_thickness

# Derived dimensions
outer_total_radius = outer_radius + lip_height
outer_inner_radius = outer_total_radius - wall_thickness
inner_outer_radius = inner_radius + wall_thickness
gap = outer_inner_radius - inner_outer_radius
mid_radius = (inner_outer_radius + outer_inner_radius) / 2

# Outer shell with lip
outer_shell = (
    cq.Workplane("XY")
    .circle(outer_total_radius)
    .extrude(cap_height + lip_height)
    .shell(-wall_thickness)
)
# Chamfer lip edges on top face
outer_shell = outer_shell.faces(">Z").edges().chamfer(chamfer)

# Inner wall (no lip)
inner_shell = (
    cq.Workplane("XY")
    .circle(inner_radius + wall_thickness)
    .extrude(cap_height)
    .shell(-wall_thickness)
)

# Radial ribs connecting walls (three equally spaced)
rib = (
    cq.Workplane("YZ")
    .transformed(offset=(mid_radius, 0, 0))
    .rect(gap, cap_height)
    .extrude(rib_thickness)
)
rib1 = rib
rib2 = rib.rotate((0, 0, 0), (0, 0, 1), 120)
rib3 = rib.rotate((0, 0, 0), (0, 0, 1), 240)
ribs = rib1.union(rib2).union(rib3)

# Combine shells and ribs
combined = outer_shell.union(inner_shell).union(ribs)

# Threaded insert (blind hole) on top face
result = combined.faces(">Z").workplane().hole(thread_diameter, depth=thread_length)

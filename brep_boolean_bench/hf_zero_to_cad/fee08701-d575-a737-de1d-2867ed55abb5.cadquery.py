import cadquery as cq

# Core dimensions
outer_diameter = 80.0
inner_diameter = 30.0
ring_thickness = 15.0
clearance_hole_diameter = 10.0
groove_width = 12.0
groove_depth = 5.0
groove_angle = 30.0  # taper angle for undercut pocket
outer_chamfer = 1.0
rib_width = 40.0
rib_thickness = 3.0
boss_diameter = 8.0
boss_height = 5.0

# Base ring
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(ring_thickness)
)

# Undercut milled pocket on outer face
pocket_offset = outer_diameter / 2 - groove_depth / 2
result = (
    result
    .faces(">Z")
    .workplane()
    .center(pocket_offset, 0)
    .rect(groove_width, groove_depth)
    .cutBlind(-groove_depth, taper=groove_angle)
)

# Through clearance hole (threaded clearance)
result = (
    result
    .cut(
        cq.Workplane("XY")
        .center(0, 0)
        .circle(clearance_hole_diameter / 2)
        .extrude(ring_thickness)
    )
)

# Internal rib for stiffness (cut from inner face upward)
result = (
    result
    .faces("<Z")
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_thickness)
    .cutBlind(-rib_thickness)
)

# Central boss for mounting (protrusion on inner side)
result = (
    result
    .faces("<Z")
    .workplane()
    .center(0, 0)
    .circle(boss_diameter / 2)
    .extrude(boss_height)
)

# Chamfers on outer cylindrical edge and inner cylindrical edge
result = (
    result
    .edges("|Z")
    .chamfer(outer_chamfer)
)

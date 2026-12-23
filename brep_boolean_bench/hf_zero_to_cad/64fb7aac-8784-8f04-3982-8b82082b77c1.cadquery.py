import cadquery as cq

# Dimensions (max 100 units)
outer_radius = 45.0
thickness = 6.0
# Central dome parameters
dome_radius = 12.0
dome_height = 4.0
# Peripheral groove parameters
groove_radius = 30.0
groove_depth = 1.0
# Set‑screw pocket parameters
set_screw_radius = 2.0
set_screw_offset = 30.0
set_screw_depth = thickness * 0.8
# Chamfer size for safety edges
edge_chamfer = 0.5

# Base knob body by revolving a composite profile (includes dome)
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(0, thickness)
    .threePointArc((dome_radius / 2, thickness + dome_height * 1.5), (dome_radius, thickness + dome_height))
    .lineTo(outer_radius, thickness + dome_height)
    .lineTo(outer_radius, 0)
    .close()
    .revolve()
)

# Peripheral groove cut on top planar annulus
result = (
    profile
    .workplane(offset=thickness + dome_height)  # XY plane at top
    .circle(groove_radius)
    .cutBlind(-groove_depth)
)

# Set‑screw pocket (radial blind hole on side)
set_screw_pocket = (
    cq.Workplane("YZ")
    .center(set_screw_offset, thickness / 2)
    .circle(set_screw_radius)
    .extrude(set_screw_depth)
)

# Apply set‑screw cut and chamfer the outer rim
result = (
    result
    .cut(set_screw_pocket)
    .faces("<Z")  # select bottom face to avoid selecting curved top
    .edges()
    .chamfer(edge_chamfer)
)

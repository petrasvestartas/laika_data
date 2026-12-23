import cadquery as cq

# Parameters
length = 80.0
width = 40.0
thickness = 8.0
rib_width = 12.0
rib_height = 6.0
rib_offset = 10.0
rib_margin = 5.0
pocket_length = 30.0
pocket_width = 20.0
pocket_depth = 4.0
hole_diameter = 6.0
hole_spacing_x = 40.0
hole_spacing_y = 20.0
chamfer_size = 0.8
counterbore_dia = 10.0
counterbore_depth = 2.0
boss_dia = 12.0
boss_height = 4.0

# Base plate
result = (
    cq.Workplane("XY")
    .box(length, width, thickness)
)

# Primary rib on top face, offset from one side
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, -width/2 + rib_offset)
    .rect(length - 2*rib_margin, rib_width)
    .extrude(rib_height)
)

# Secondary rib opposite side for symmetry
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, width/2 - rib_offset)
    .rect(length - 2*rib_margin, rib_width)
    .extrude(rib_height)
)

# Blind pocket on central top area
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(pocket_length, pocket_width)
    .cutBlind(pocket_depth)
)

# Counterbored through holes (4) arranged in rectangle pattern
hole_positions = [
    (-hole_spacing_x/2, -hole_spacing_y/2),
    (hole_spacing_x/2, -hole_spacing_y/2),
    (-hole_spacing_x/2, hole_spacing_y/2),
    (hole_spacing_x/2, hole_spacing_y/2),
]
for (x, y) in hole_positions:
    result = (
        result
        .faces(">Z")
        .workplane()
        .center(x, y)
        .hole(hole_diameter)
    )
    result = (
        result
        .faces(">Z")
        .workplane()
        .center(x, y)
        .hole(counterbore_dia, depth=counterbore_depth)
    )

# Central cylindrical boss for mounting on top face
result = (
    result
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .circle(boss_dia/2)
    .extrude(boss_height)
)

# Chamfer vertical edges for safety
result = (
    result
    .edges("+Z")
    .chamfer(chamfer_size)
)

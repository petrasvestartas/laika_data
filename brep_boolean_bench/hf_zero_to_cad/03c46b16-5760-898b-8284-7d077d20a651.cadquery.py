import cadquery as cq

block_length = 80.0
block_width = 50.0
block_height = 20.0
clearance_dia = 30.0
mounting_hole_dia = 8.0
mounting_offset = 10.0
rib_height = 5.0
rib_width = 20.0
rib_length = 60.0
pocket_depth = 10.0
pocket_width = 30.0
pocket_length = 40.0
fillet_radius = 1.0

result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)
result = result.faces(">Z").workplane().hole(clearance_dia)

m_offsets = [
    (block_length/2 - mounting_offset, block_width/2 - mounting_offset),
    (-(block_length/2 - mounting_offset), block_width/2 - mounting_offset),
    (-(block_length/2 - mounting_offset), -(block_width/2 - mounting_offset)),
    (block_length/2 - mounting_offset, -(block_width/2 - mounting_offset)),
]
for x, y in m_offsets:
    result = result.faces(">Z").workplane().pushPoints([(x, y)]).hole(mounting_hole_dia)

result = (
    result.faces(">Z").workplane()
    .rect(rib_length, rib_width)
    .extrude(rib_height)
)

result = (
    result.faces(">X").workplane()
    .center(-pocket_depth/2, 0)
    .rect(pocket_length, pocket_width)
    .cutBlind(pocket_depth)
)

result = result.edges("|Z").fillet(fillet_radius)

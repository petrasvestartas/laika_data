import cadquery as cq

block_len = 80.0
block_wid = 50.0
block_hgt = 20.0
pocket_len = 40.0
pocket_wid = 30.0
pocket_depth = 10.0
hole_dia = 8.0
hole_offset_x = 20.0
hole_offset_y = 20.0
mount_hole_dia = 5.0
mount_hole_offset = 10.0
chamfer_size = 2.0
rib_height = 5.0
rib_thickness = 4.0
rib_spacing = 20.0

# Base block
result = cq.Workplane("XY").box(block_len, block_wid, block_hgt)

# Rectangular pocket centered on top face
result = (
    result.faces(">Z")
    .workplane()
    .rect(pocket_len, pocket_wid)
    .cutBlind(-pocket_depth)
)

# Chamfer vertical edges (corner chamfer effect)
result = result.edges("|Z").chamfer(chamfer_size)

# Central threaded M8 hole (through)
result = (
    result.faces(">Z")
    .workplane()
    .center(-block_len/2 + hole_offset_x, -block_wid/2 + hole_offset_y)
    .hole(hole_dia)
)
# Chamfer entry of M8 hole for clearance
result = result.faces(">Z").edges().chamfer(chamfer_size/2)

# Four mounting holes near corners
corner_coords = [
    ( mount_hole_offset,  mount_hole_offset),
    (-mount_hole_offset,  mount_hole_offset),
    ( mount_hole_offset, -mount_hole_offset),
    (-mount_hole_offset, -mount_hole_offset),
]
for x_off, y_off in corner_coords:
    result = (
        result.faces(">Z")
        .workplane()
        .center(x_off, y_off)
        .hole(mount_hole_dia)
    )

# Add ribs on the -X side for stiffness
num_ribs = int((block_wid - 2 * rib_spacing) / rib_spacing) + 1
for i in range(num_ribs):
    y_pos = -block_wid/2 + rib_spacing + i * rib_spacing
    rib = (
        cq.Workplane("YZ")
        .box(rib_thickness, block_hgt, rib_height)
        .translate((-block_len/2 - rib_thickness/2, y_pos, 0))
    )
    result = result.union(rib)

# Final solid ready in 'result'

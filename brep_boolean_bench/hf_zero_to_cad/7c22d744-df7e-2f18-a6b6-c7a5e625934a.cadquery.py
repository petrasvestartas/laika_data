import cadquery as cq

# Parameters
base_length = 80.0
channel_width = 30.0
channel_height = 20.0
wall_thickness = 4.0
lip_width = 12.0
lip_height = 6.0
mount_hole_dia = 5.0
mount_hole_spacing = 40.0
rib_width = 4.0
rib_height = 3.0
rib_spacing = 12.0
chamfer_dist = 1.0

# Derived dimensions
main_block_width = channel_width + 2 * wall_thickness
main_block_height = channel_height + wall_thickness

# Main block centered at origin
main_block = (
    cq.Workplane("XY")
    .box(base_length, main_block_width, main_block_height)
)

# Stepped outer lip on +Y side, overlapping wall for a solid union
lip = (
    cq.Workplane("XY")
    .box(base_length, lip_width, lip_height)
    .translate((0,
               main_block_width/2 - wall_thickness/2 + lip_width/2,
               main_block_height/2 + lip_height/2))
)

combined = main_block.union(lip)

# Interior channel cavity positioned so that its bottom sits on the bottom wall and top aligns with top face
cavity_center_z = -main_block_height/2 + wall_thickness + channel_height/2
channel_void = (
    cq.Workplane("XY")
    .box(base_length, channel_width, channel_height)
    .translate((0, 0, cavity_center_z))
)

result = combined.cut(channel_void)

# Ribs on inner side of channel walls, placed at mid‑height for reinforcement
rib_z_center = 0.0
num_ribs = int((base_length - rib_spacing) // rib_spacing)
for i in range(num_ribs):
    x_pos = -base_length/2 + rib_spacing + i * rib_spacing
    left_rib = (
        cq.Workplane("XY")
        .box(rib_width, wall_thickness, rib_height)
        .translate((x_pos,
                   -channel_width/2 - wall_thickness/2,
                   rib_z_center))
    )
    right_rib = (
        cq.Workplane("XY")
        .box(rib_width, wall_thickness, rib_height)
        .translate((x_pos,
                   channel_width/2 + wall_thickness/2,
                   rib_z_center))
    )
    result = result.union(left_rib).union(right_rib)

# Mounting holes through the +Y outer face, centered vertically
hole_offset_z = wall_thickness / 2
hole_positions = [(-mount_hole_spacing/2, hole_offset_z), (mount_hole_spacing/2, hole_offset_z)]
result = result.faces(">Y").workplane().pushPoints(hole_positions).hole(mount_hole_dia)

# Chamfer top perimeter edges for safety
result = result.faces(">Z").edges().chamfer(chamfer_dist)

import cadquery as cq

# Parameters
block_length = 60.0
block_width = 40.0
block_height = 20.0
key_width = 10.0
key_depth = 12.0
key_length = 45.0
key_offset_y = 0.0
set_screw_dia = 5.0
set_screw_head_dia = 9.0
set_screw_head_depth = 3.0
set_screw_offset_x = 0.0
fillet_radius = 1.0
chamfer_dist = 0.8
mount_hole_dia = 4.0
mount_hole_offset = 12.0
rib_width = 5.0
rib_height = 5.0
rib_spacing = 12.0
rib_rows = 3
rib_cols = 2

# Base block
result = (cq.Workplane('XY')
          .rect(block_length, block_width)
          .extrude(block_height))

# Keyway with interior fillet before cutting
keyway = (cq.Workplane('XY')
          .center(0, key_offset_y)
          .rect(key_length, key_width)
          .extrude(-key_depth)
          .edges("|Z")
          .fillet(fillet_radius))
result = result.cut(keyway)

# Set screw counterbore intersecting keyway
result = (result.faces('>Z')
          .workplane()
          .center(set_screw_offset_x, 0)
          .cboreHole(set_screw_dia, set_screw_head_dia, set_screw_head_depth))

# Mounting holes on X faces (four per face)
for side in ['>X', '<X']:
    result = (result.faces(side)
              .workplane()
              .pushPoints([(-mount_hole_offset, -mount_hole_offset),
                           (-mount_hole_offset, mount_hole_offset),
                           (mount_hole_offset, -mount_hole_offset),
                           (mount_hole_offset, mount_hole_offset)])
              .hole(mount_hole_dia))

# Ribs on bottom face for stiffness (grid pattern)
result = (result.faces('<Z')
          .workplane()
          .rect(rib_width, rib_width)
          .rarray(rib_spacing, rib_spacing, rib_rows, rib_cols)
          .extrude(rib_height))

# Chamfer outer edges for safety
result = result.edges('>Z').chamfer(chamfer_dist)

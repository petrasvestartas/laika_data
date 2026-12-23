import cadquery as cq

base_length = 80.0
base_width = 60.0
base_thickness = 5.0
pad_length = 30.0
pad_width = 20.0
pad_height = 2.0
chamfer_dist = 1.0
rib_thickness = 2.0
rib_height = 3.0
rib_spacing = 20.0
hole_diameter = 3.0
hole_grid_x = 4
hole_grid_y = 3
hole_pitch_x = 15.0
hole_pitch_y = 15.0
mount_hole_diameter = 2.0
mount_hole_offset = 5.0

# Base slab
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)

# Raised mounting pad on top
pad = cq.Workplane('XY').rect(pad_length, pad_width).extrude(pad_height).translate((0, 0, base_thickness))
result = result.union(pad)

# Add structural ribs on bottom side
rib_length = base_length - 2 * rib_spacing
rib = cq.Workplane('XY').rect(rib_length, rib_thickness).extrude(rib_height)
num_ribs = int((base_width - 2 * rib_spacing) / rib_spacing) + 1
for i in range(num_ribs):
    y_offset = -base_width/2 + rib_spacing + i * rib_spacing
    rib_instance = rib.translate((0, y_offset, 0))
    result = result.union(rib_instance)

# Drill cooling holes through base (grid pattern)
hole_positions = []
for i in range(hole_grid_x):
    for j in range(hole_grid_y):
        x = -base_length/2 + rib_spacing + i * hole_pitch_x
        y = -base_width/2 + rib_spacing + j * hole_pitch_y
        hole_positions.append((x, y))
result = result.faces('>Z').workplane().pushPoints(hole_positions).hole(hole_diameter)

# Mounting holes on raised pad (four corners offset)
mount_hole_positions = [
    ( -pad_length/2 + mount_hole_offset, -pad_width/2 + mount_hole_offset),
    (  pad_length/2 - mount_hole_offset, -pad_width/2 + mount_hole_offset),
    ( -pad_length/2 + mount_hole_offset,  pad_width/2 - mount_hole_offset),
    (  pad_length/2 - mount_hole_offset,  pad_width/2 - mount_hole_offset),
]
result = result.faces('>Z').workplane().pushPoints(mount_hole_positions).hole(mount_hole_diameter)

# Chamfer outer perimeter edges
result = result.edges('>>Z').chamfer(chamfer_dist)

import cadquery as cq

block_length = 80.0
block_width = 50.0
block_height = 30.0
pipe_diameter = 15.0
pipe_radius = pipe_diameter / 2.0
branch_diameter = 12.0
branch_radius = branch_diameter / 2.0
fillet_radius = 3.0
chamfer_distance = 2.0
mount_hole_diameter = 6.0
mount_hole_spacing = 30.0
rib_height = 5.0
rib_thickness = 3.0
rib_spacing = 20.0
rib_depth = 5.0

# Base block
base = cq.Workplane("XY").box(block_length, block_width, block_height)

# Main pipe along X axis
main_pipe = cq.Workplane("YZ").center(0, 0).circle(pipe_radius).extrude(block_length)
base = base.cut(main_pipe)

# Branch pipe along Y axis intersecting at center
branch_pipe = cq.Workplane("XZ").center(0, 0).circle(branch_radius).extrude(block_width)
base = base.cut(branch_pipe)

# Fillet on internal intersection edges (approximate selection)
base = base.edges("<<X and |Z").fillet(fillet_radius)

# Chamfer outer edges of the block
base = base.edges(">>Z or <<Z or >X or <X or >Y or <Y").chamfer(chamfer_distance)

# Mounting holes on top face, 4-hole pattern centered
hole_x_positions = [-mount_hole_spacing/2, mount_hole_spacing/2]
hole_y_positions = [-mount_hole_spacing/2, mount_hole_spacing/2]
points = [(x, y) for x in hole_x_positions for y in hole_y_positions]
base = base.faces(">Z").workplane().pushPoints(points).hole(mount_hole_diameter)

# Internal ribs on the +Y interior wall to stiffen block
rib_count = int((block_length - rib_spacing) / rib_spacing) + 1
rib_positions = [ -block_length/2 + rib_spacing/2 + i * rib_spacing for i in range(rib_count) ]
for xp in rib_positions:
    rib = (cq.Workplane("XY")
           .center(xp, 0)
           .rect(rib_thickness, rib_height)
           .extrude(-rib_depth)
           .translate((0, block_width/2, 0)))
    base = base.union(rib)

result = base
import cadquery as cq

# Parameters
max_dim = 100
arm_length = 70
arm_width = 25
base_length = 30
base_width = 20
thickness = 8
wall = 2
rib_width = 4
rib_spacing = 12
pilot_hole_dia = 4
pilot_hole_offset = 15
chamfer = 0.8

# Base block
base = cq.Workplane("XY").box(base_length, base_width, thickness)

# Arm block centered extending from base
arm = cq.Workplane("XY").center(base_length/2 + arm_length/2, 0).box(arm_length, arm_width, thickness)

# Union base and arm
union_shape = base.union(arm)

# Calculate number of ribs
num_ribs = int((arm_length - rib_width) // rib_spacing) + 1
rib_positions = [base_length/2 + i * rib_spacing + rib_width/2 for i in range(num_ribs)]
points = [(x, 0) for x in rib_positions]
# Ribs inside arm region (clearance from walls)
ribs = cq.Workplane("XY").pushPoints(points).box(rib_width, arm_width - 2*wall, thickness)

# Combine ribs with main body
combined = union_shape.union(ribs)

# Chamfer outer vertical edges
combined = combined.edges("|Z").chamfer(chamfer)

# Shell to create interior cavity
hollowed = combined.shell(-wall)

# Drill pilot hole through top surface
result = hollowed.faces(">Z").workplane().center(pilot_hole_offset, 0).hole(pilot_hole_dia)

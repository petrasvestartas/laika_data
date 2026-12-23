import cadquery as cq

# Parameters
outer_radius = 45.0
wall_thickness = 5.0
inner_radius = outer_radius - wall_thickness
total_length = 70.0
base_thickness = 5.0
rib_width = 8.0
rib_height = 4.0
rib_depth = 6.0
rib_spacing = 12.0
fillet_radius = 2.0
slot_width = 4.0
slot_length = 15.0
slot_depth = wall_thickness - 1.0
slot_count = 4
slot_z = total_length - 10.0

# Base cylinder
cylinder = (
    cq.Workplane("XZ")
    .center(0, 0)
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, total_length)
    .lineTo(0, total_length)
    .close()
    .revolve()
)

# Rib positions along Z
num_ribs = int((total_length - base_thickness) // rib_spacing)
rib_z_positions = [base_thickness + i * rib_spacing for i in range(num_ribs)]

# Create combined solid with ribs and top cap before shelling
combined = cylinder
for z in rib_z_positions:
    rib = (
        cq.Workplane("XY")
        .box(rib_depth, rib_height, rib_width)
        .translate((outer_radius - rib_depth/2, 0, z))
    )
    combined = combined.union(rib)

top_cap = (
    cq.Workplane("XY")
    .circle(outer_radius - fillet_radius)
    .extrude(fillet_radius)
    .translate((0, 0, total_length - fillet_radius))
)
combined = combined.union(top_cap)

# Shell to create hollow interior with internal ribs retained
shelled = combined.shell(wall_thickness)

# Patterned clearance slots around outer circumference near the top (partial cut)
result = shelled
for i in range(slot_count):
    angle = i * 360.0 / slot_count
    slot = (
        cq.Workplane("XY")
        .box(slot_depth, slot_width, slot_length)
        .translate((outer_radius - wall_thickness/2, 0, slot_z))
        .rotate((0, 0, 0), (0, 0, 1), angle)
    )
    result = result.cut(slot)

result = result
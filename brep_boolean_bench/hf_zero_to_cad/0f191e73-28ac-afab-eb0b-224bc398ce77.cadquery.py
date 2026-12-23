import cadquery as cq

rail_length = 100.0
rail_width = 30.0
rail_thickness = 10.0
wall_thickness = 2.0
groove_width = 8.0
groove_depth = 6.0
slot_width = 4.0
slot_height = 2.0
groove_spacing = 20.0
hole_diameter = 5.0
hole_spacing = 12.0
hole_edge_margin = 10.0
rib_width = 4.0
rib_height = 2.0
rib_spacing = 10.0
chamfer_dim = 0.5

base = (
    cq.Workplane("XY")
    .rect(rail_length, rail_width)
    .extrude(rail_thickness)
)

# Ribs on bottom face for stiffness
num_ribs = int((rail_length - 2 * wall_thickness) // rib_spacing) + 1
rib_x_positions = [wall_thickness + i * rib_spacing for i in range(num_ribs)]
for x in rib_x_positions:
    rib = (
        cq.Workplane("XY")
        .rect(rib_width, rail_width - 2 * wall_thickness)
        .extrude(rib_height)
        .translate((x - rail_length / 2, 0, 0))
    )
    base = base.union(rib)

# Double T‑groove profile (void)
large_cut = (
    cq.Workplane("XY")
    .rect(groove_width, groove_depth)
    .extrude(rail_thickness)
)
neck_cut = (
    cq.Workplane("XY")
    .rect(groove_width - slot_width, slot_height)
    .translate((0, groove_depth / 2 - slot_height / 2, 0))
    .extrude(rail_thickness)
)
t_groove_void = large_cut.union(neck_cut)

offset = (rail_width / 2) - wall_thickness - groove_width / 2
first_groove = t_groove_void.translate((0, offset, 0))
second_groove = t_groove_void.translate((0, -offset, 0))
base = base.cut(first_groove)
base = base.cut(second_groove)

# Clearance holes along length, centered between grooves
num_holes = int((rail_length - 2 * hole_edge_margin) // hole_spacing) + 1
for i in range(num_holes):
    x = -rail_length / 2 + hole_edge_margin + i * hole_spacing
    base = base.faces(">Z").workplane().center(x, 0).hole(hole_diameter)

# Small chamfer on outer vertical edges
base = base.edges("|Z").chamfer(chamfer_dim)

result = base
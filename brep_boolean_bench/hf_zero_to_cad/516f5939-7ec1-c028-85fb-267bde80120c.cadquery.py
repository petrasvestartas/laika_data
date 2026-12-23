import cadquery as cq

bracket_width = 60
bracket_height = 40
base_thickness = 6
edge_margin = 8
rib_width = 4
rib_thickness = 8
rib_height = 8
rib_spacing = 16
num_ribs = int((bracket_width - 2 * edge_margin) / rib_spacing) + 1
slot_length = 20
slot_width = 4
cable_hole_diameter = 5
cable_hole_radius = cable_hole_diameter / 2
chamfer_size = 0.5

base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(base_thickness)
)

result = base

rib_positions = []
start_x = -bracket_width / 2 + edge_margin
for i in range(num_ribs):
    pos = start_x + i * rib_spacing
    rib_positions.append(pos)

for idx, x_pos in enumerate(rib_positions):
    rib = (
        cq.Workplane("XY")
        .center(x_pos, 0)
        .rect(rib_width, rib_thickness)
        .extrude(rib_height)
        .translate((0, 0, base_thickness))
    )
    result = result.union(rib)
    if idx == len(rib_positions) // 2:
        slot = (
            cq.Workplane("XY")
            .center(x_pos, 0)
            .rect(slot_length, slot_width)
            .extrude(rib_height + 1)
            .translate((0, 0, base_thickness))
        )
        result = result.cut(slot)

cable_hole = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cable_hole_radius)
    .extrude(base_thickness + rib_height)
)
result = result.cut(cable_hole)

result = result.edges("|Z").chamfer(chamfer_size)

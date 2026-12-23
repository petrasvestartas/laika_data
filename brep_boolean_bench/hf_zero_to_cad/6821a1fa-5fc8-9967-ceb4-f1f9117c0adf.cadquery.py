import cadquery as cq
overall_width = 80
overall_depth = 60
overall_height = 30
wall_thickness = 3
latch_width = 12
latch_height = 8
latch_thickness = 4
latch_flex_gap = 0.5
rib_width = 10
rib_height = 6
rib_spacing = 15
cable_entry_width = 20
cable_entry_height = 10
cable_chamfer = 1
edge_chamfer = 0.2
base_sketch = (
    cq.Sketch()
    .rect(overall_width, overall_depth, mode='a')
    .rect(overall_width - 2*wall_thickness, overall_depth - 2*wall_thickness, mode='s')
)
result = (
    cq.Workplane('XY')
    .placeSketch(base_sketch)
    .extrude(overall_height)
)
rib_count = int((overall_width - 2*wall_thickness) // rib_spacing)
start_x = - (overall_width/2) + wall_thickness + rib_spacing/2
for i in range(rib_count):
    x = start_x + i * rib_spacing
    rib = (
        cq.Workplane('XY')
        .center(x, 0)
        .rect(rib_width, overall_depth - 2*wall_thickness)
        .extrude(rib_height)
    )
    result = result.union(rib)
# latch
latch = (
    cq.Workplane('XY')
    .center(0, overall_depth/2 - wall_thickness/2)
    .rect(latch_width, latch_thickness)
    .extrude(latch_height)
)
result = result.union(latch)
# flex gap cut
result = (
    result.faces('>Z')
    .workplane()
    .center(0, latch_height/2 - latch_flex_gap/2)
    .rect(latch_width - 2*latch_flex_gap, latch_flex_gap)
    .cutBlind(-latch_thickness)
)
# cable entry cut
result = (
    result.faces('<X')
    .workplane()
    .center(0, overall_height/2 - cable_entry_height/2)
    .rect(cable_entry_width, cable_entry_height)
    .cutBlind(-wall_thickness)
)
# chamfer vertical edges
result = result.edges('|Z').chamfer(edge_chamfer)

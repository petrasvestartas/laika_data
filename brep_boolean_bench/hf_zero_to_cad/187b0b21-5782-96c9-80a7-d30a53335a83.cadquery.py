import cadquery as cq

leaf_length = 80.0
leaf_width = 30.0
leaf_thickness = 5.0
edge_fillet_radius = 2.0
knuckle_radius = 6.0
knuckle_offset = 10.0
hole_diameter = 4.0
hole_spacing = 20.0
hole_pattern_offset = 12.0
chamfer_size = 0.8
rib_height = 1.5
rib_width = 5.0
rib_spacing = 15.0
rib_length = leaf_length - 10.0

base_sketch = (
    cq.Workplane("XY")
    .sketch()
    .rect(leaf_length, leaf_width)
    .vertices()
    .fillet(edge_fillet_radius)
    .finalize()
)

result = cq.Workplane("XY").add(base_sketch).extrude(leaf_thickness)

knuckle_center_x = -leaf_length / 2 + knuckle_offset
result = (
    result.faces(">Z")
    .workplane()
    .center(knuckle_center_x, 0)
    .circle(knuckle_radius)
    .cutBlind(-leaf_thickness - 0.1)
)

result = result.edges(">Z").chamfer(chamfer_size)

hole_centers = []
first_x = leaf_length / 2 - hole_pattern_offset
for i in range(3):
    hole_centers.append((first_x - i * hole_spacing, 0))
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(hole_centers)
    .hole(hole_diameter)
)

rib_count = int((leaf_length - 10) // rib_spacing) + 1
rib_offsets = [(-leaf_length / 2 + 5 + i * rib_spacing) for i in range(rib_count)]
for offset in rib_offsets:
    rib_top = (
        cq.Workplane("XY")
        .center(offset, 0)
        .rect(rib_width, rib_length)
        .extrude(rib_height)
    )
    result = result.union(rib_top)
    rib_bottom = (
        cq.Workplane("XY")
        .center(offset, 0)
        .rect(rib_width, rib_length)
        .extrude(-rib_height)
    )
    result = result.union(rib_bottom)

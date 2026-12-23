import cadquery as cq

# Parameters
outer_diameter = 80.0
wall_thickness = 4.0
inner_diameter = outer_diameter - 2 * wall_thickness
length = 100.0
rib_count = 4
rib_spacing = length / (rib_count + 1)
rib_height = 6.0
rib_width = 4.0
split_depth = wall_thickness + 1.0
split_width = 5.0
chamfer_distance = 1.0

# Base cylinder
base = cq.Workplane("XY").circle(outer_diameter / 2).extrude(length)
# Shell to create thin wall
result = base.shell(-wall_thickness)

# Add circular ribs (annular rings) at spaced positions
for i in range(1, rib_count + 1):
    z_pos = i * rib_spacing
    outer_rib = (
        cq.Workplane("XY")
        .circle(outer_diameter / 2 + rib_height)
        .extrude(rib_width)
    )
    inner_cut = (
        cq.Workplane("XY")
        .circle(outer_diameter / 2)
        .extrude(rib_width)
    )
    rib = outer_rib.cut(inner_cut).translate((0, 0, z_pos - rib_width / 2))
    result = result.union(rib)

# Create split line cut (partial depth cut along side)
split_box = (
    cq.Workplane("YZ")
    .box(split_depth, split_width, length)
    .translate((outer_diameter / 2 - split_depth / 2, 0, 0))
)
result = result.cut(split_box)

# Chamfer all vertical edges (|Z) to break sharpness on split line and elsewhere
result = result.edges("|Z").chamfer(chamfer_distance)

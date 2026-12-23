import cadquery as cq

leaf_length = 80.0
leaf_width = 30.0
leaf_thickness = 8.0
rib_offset = 2.0
rib_height = 3.0
hole_diameter = 5.0
blind_hole_depth = 6.0
chamfer_size = 0.7
stiff_rib_width = 4.0
stiff_rib_height = 5.0
stiff_rib_spacing = 20.0

half_width = leaf_width / 2.0
rib_radius = half_width + rib_offset

base = (
    cq.Workplane('XY')
    .moveTo(-leaf_length/2, -half_width)
    .lineTo(leaf_length/2, -half_width)
    .threePointArc((leaf_length/2 + half_width, 0), (leaf_length/2, half_width))
    .lineTo(-leaf_length/2, half_width)
    .threePointArc((-leaf_length/2 - half_width, 0), (-leaf_length/2, -half_width))
    .close()
    .extrude(leaf_thickness)
)

rib = (
    cq.Workplane('XY')
    .moveTo(-leaf_length/2 - rib_offset, -half_width - rib_offset)
    .lineTo(leaf_length/2 + rib_offset, -half_width - rib_offset)
    .threePointArc((leaf_length/2 + rib_offset + rib_radius, 0), (leaf_length/2 + rib_offset, half_width + rib_offset))
    .lineTo(-leaf_length/2 - rib_offset, half_width + rib_offset)
    .threePointArc((-leaf_length/2 - rib_offset - rib_radius, 0), (-leaf_length/2 - rib_offset, -half_width - rib_offset))
    .close()
    .extrude(rib_height)
    .translate((0, 0, leaf_thickness))
)

hole_cylinder = (
    cq.Workplane('XY')
    .center(0, 0)
    .circle(hole_diameter/2)
    .extrude(blind_hole_depth)
    .translate((0, 0, leaf_thickness - blind_hole_depth))
)

num_ribs = int((leaf_length - 2 * rib_offset) // stiff_rib_spacing)
stiff_ribs = cq.Workplane('XY')
for i in range(1, num_ribs + 1):
    x_pos = -leaf_length/2 + rib_offset + i * stiff_rib_spacing
    rib_piece = (
        cq.Workplane('XY')
        .pushPoints([(x_pos, 0)])
        .rect(stiff_rib_width, leaf_width - 2 * rib_offset)
        .extrude(stiff_rib_height)
        .translate((0, 0, leaf_thickness - stiff_rib_height))
    )
    stiff_ribs = stiff_ribs.union(rib_piece)

result = (
    base
    .union(rib)
    .union(stiff_ribs)
    .cut(hole_cylinder)
    .edges()
    .chamfer(chamfer_size)
)

import cadquery as cq

# Primary dimensions (max 100 units)
outer_length = 80.0
outer_width = 50.0
outer_height = 30.0
wall_thickness = 3.0
rib_thickness = 4.0
rib_spacing = 15.0
rib_clearance_top = 2.0
chamfer_size = 1.0
hole_diameter = 5.0
countersink_diameter = 9.0
countersink_angle = 82.0
hole_edge_offset = 10.0
hole_row_spacing = 12.0
hole_column_spacing = 20.0

# Create outer solid and hollow it to form duct
outer_box = (
    cq.Workplane('XY')
    .box(outer_length, outer_width, outer_height, centered=(True, True, False))
)
duct = outer_box.shell(-wall_thickness)
# Chamfer outer edges along length direction for safety
duct = duct.edges('<<Z and |X').chamfer(chamfer_size)

# Internal ribbing: longitudinal ribs attached to interior bottom wall
inner_width = outer_width - 2 * wall_thickness
inner_length = outer_length - 2 * wall_thickness
rib_height = outer_height - 2 * wall_thickness - rib_clearance_top
# Compute number of ribs that fit within inner length with given spacing
num_ribs = int((inner_length - rib_spacing) // rib_spacing) + 1
rib_union = cq.Workplane('XY')
for i in range(num_ribs):
    x_offset = -inner_length / 2 + wall_thickness + i * rib_spacing + rib_spacing / 2
    rib = (
        cq.Workplane('XY')
        .center(x_offset, 0)
        .box(rib_spacing, inner_width, rib_height, centered=(True, True, False))
        .translate((0, 0, wall_thickness))
    )
    rib_union = rib_union.union(rib)
# Combine ribs with duct interior (union keeps them as solid features)
result = duct.union(rib_union)

# Countersunk holes pattern on the +X face (opening side)
hole_face = result.faces('>X')
# Define hole centers relative to face centre
hole_positions = [
    (-hole_column_spacing/2, -hole_row_spacing/2),
    ( hole_column_spacing/2, -hole_row_spacing/2),
    (-hole_column_spacing/2,  hole_row_spacing/2),
    ( hole_column_spacing/2,  hole_row_spacing/2),
]
result = (
    hole_face.workplane(offset=wall_thickness)
    .pushPoints(hole_positions)
    .cboreHole(hole_diameter, countersink_diameter, countersink_angle)
)

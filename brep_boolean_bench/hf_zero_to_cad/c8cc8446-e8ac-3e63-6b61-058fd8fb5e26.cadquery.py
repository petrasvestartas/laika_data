import cadquery as cq

block_length = 80.0
block_width = 50.0
block_height = 20.0
flange_length = 40.0
flange_thickness = 8.0
hole_diameter = 8.0
hole_spacing_x = 30.0
hole_spacing_y = 20.0
hole_edge_margin = 12.0
rib_thickness = 4.0
rib_height = 6.0
rib_spacing = 20.0
chamfer_size = 1.5
counterbore_diameter = 12.0
counterbore_depth = 3.0
pocket_depth = 3.0
pocket_margin = 6.0

base = cq.Workplane('XY').box(block_length, block_width, block_height)
flange = (
    cq.Workplane('XY')
    .box(flange_length, flange_thickness, block_height)
    .translate((0, block_width/2 + flange_thickness/2, 0))
)
joint = base.union(flange)

rib = (
    cq.Workplane('XY')
    .box(rib_thickness, block_width - 2 * hole_edge_margin, rib_height)
    .translate((0, 0, block_height/2 + rib_height/2))
)
rib1 = rib.translate((- (block_length/2 - rib_spacing/2), 0, 0))
rib2 = rib.translate(((block_length/2 - rib_spacing/2), 0, 0))
joint = joint.union(rib1).union(rib2)

pocket = (
    cq.Workplane('XY')
    .rect(block_length - 2 * pocket_margin, block_width - 2 * pocket_margin)
    .extrude(-pocket_depth)
    .translate((0, 0, block_height/2 - pocket_depth/2))
)
joint = joint.cut(pocket)

hole_x_offsets = [-hole_spacing_x/2, hole_spacing_x/2]
hole_y_offsets = [-hole_spacing_y/2, hole_spacing_y/2]
points = [(x, y) for x in hole_x_offsets for y in hole_y_offsets]
joint = (
    joint.faces('>Z')
    .workplane()
    .pushPoints(points)
    .hole(hole_diameter)
)

joint = (
    joint.faces('>Z')
    .workplane()
    .pushPoints(points)
    .cboreHole(counterbore_diameter, hole_diameter, counterbore_depth)
)

joint = joint.edges('|Z').chamfer(chamfer_size)

result = joint

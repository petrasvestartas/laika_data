import cadquery as cq

block_length = 60.0
block_width = 40.0
block_height = 20.0
flange_length = 25.0
flange_thickness = 8.0
hole_diameter = 5.0
hole_spacing = 30.0
rib_width = 6.0
rib_spacing = 12.0
rib_depth = 5.0
chamfer_dist = 2.0
fillet_radius = 1.0

base = (
    cq.Workplane('XY')
    .rect(block_length, block_width)
    .extrude(block_height)
)

flange = (
    base.faces('>X')
    .workplane()
    .rect(flange_length, block_width)
    .extrude(flange_thickness)
)

part = base.union(flange)

part = (
    part.faces('>Z')
    .workplane()
    .pushPoints([(-hole_spacing/2, 0), (hole_spacing/2, 0)])
    .hole(hole_diameter)
)

rib_cols = int(block_length / rib_spacing)
rib_rows = int(block_width / rib_spacing)
part = (
    part.faces('>Z')
    .workplane()
    .rarray(rib_spacing, rib_spacing, rib_cols, rib_rows, center=True)
    .rect(rib_width, rib_width)
    .cutBlind(rib_depth)
)

part = part.edges('>X').chamfer(chamfer_dist)

result = part.edges('>Z').fillet(fillet_radius)

import cadquery as cq

# Parameters
block_length = 80.0
block_width = 60.0
block_height = 20.0
shell_thickness = 2.0
shaft_diameter = 12.0
corner_offset = 10.0
cbore_hole_radius = 3.0
cbore_outer_radius = 5.5
cbore_depth = 4.0
fillet_radius = 2.0
chamfer_size = 0.5
rib_length = 40.0
rib_width = 20.0
rib_height = 3.0

# Base solid
result = (
    cq.Workplane('XY')
    .box(block_length, block_width, block_height)
    .shell(-shell_thickness)
    .faces('>Z')
    .workplane()
    .hole(shaft_diameter)
    .faces('>Z')
    .workplane()
    .rect(block_length - 2 * corner_offset, block_width - 2 * corner_offset, forConstruction=True)
    .vertices()
    .cboreHole(cbore_hole_radius, cbore_outer_radius, cbore_depth)
    .faces('>Z')
    .workplane()
    .rect(rib_length, rib_width)
    .extrude(rib_height)
    .edges('|Z')
    .fillet(fillet_radius)
    .faces('>Z')
    .chamfer(chamfer_size)
)

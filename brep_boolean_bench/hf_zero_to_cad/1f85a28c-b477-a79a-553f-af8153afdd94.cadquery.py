import cadquery as cq

channel_length = 80.0
channel_width = 40.0
channel_height = 30.0
wall_thickness = 2.0
chamfer_size = 1.0
mounting_hole_diameter = 4.0
hole_spacing = 30.0
hole_offset_z = wall_thickness + 5.0
notch_width = 10.0
notch_height = 10.0
notch_depth = wall_thickness
rib_width = 5.0
rib_length = channel_length - 4.0 * wall_thickness
rib_height = wall_thickness
inner_length = channel_length - 2.0 * wall_thickness
inner_width = channel_width - 2.0 * wall_thickness
inner_height = channel_height - wall_thickness

outer_block = cq.Workplane("XY").box(channel_length, channel_width, channel_height, centered=(True, True, False))
inner_cut = cq.Workplane("XY").box(inner_length, inner_width, inner_height, centered=(True, True, False)).translate((0, 0, wall_thickness))

result = (
    outer_block
    .faces("<Z")
    .workplane()
    .rect(rib_width, rib_length)
    .extrude(rib_height)
    .faces(">Y")
    .workplane()
    .center(0, channel_height/2 - notch_height/2)
    .rect(notch_width, notch_height)
    .cutBlind(-notch_depth)
    .faces(">Z")
    .edges()
    .chamfer(chamfer_size)
    .cut(inner_cut)
    .faces(">Y")
    .workplane()
    .pushPoints([(-hole_spacing/2, hole_offset_z), (hole_spacing/2, hole_offset_z)])
    .hole(mounting_hole_diameter)
    .faces("<Y")
    .workplane()
    .pushPoints([(-hole_spacing/2, hole_offset_z), (hole_spacing/2, hole_offset_z)])
    .hole(mounting_hole_diameter)
)

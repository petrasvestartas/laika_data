import cadquery as cq

plate_length = 80.0
plate_width = 50.0
plate_thickness = 5.0
triangle_height = 30.0
hole_spacing = 40.0
tap_clearance = 5.0
cbore_diameter = 7.5
cbore_depth = 2.0
rib_width = 6.0
rib_height = 3.0
rib_margin = 5.0
rib_offset = 10.0
rib_overlap = 0.5
chamfer_distance = 1.0

base = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_thickness)

base = (
    base.faces('<Y')
    .workplane()
    .moveTo(-plate_length/2, 0)
    .lineTo(plate_length/2, 0)
    .lineTo(0, triangle_height)
    .close()
    .cutBlind(-plate_thickness)
)

base = (
    base.faces('>Z')
    .workplane()
    .rect(hole_spacing, 0, forConstruction=True)
    .vertices()
    .cboreHole(tap_clearance, cbore_diameter, cbore_depth)
)

rib1 = (
    cq.Workplane('XY', origin=(0, 0, -rib_overlap))
    .rect(plate_length - 2 * rib_margin, rib_width)
    .extrude(rib_height + rib_overlap)
)

rib2 = (
    cq.Workplane('XY', origin=(0, 0, -rib_overlap))
    .center(0, rib_offset)
    .rect(plate_length - 2 * rib_margin, rib_width)
    .extrude(rib_height + rib_overlap)
)

result_body = base.union(rib1).union(rib2)
result = result_body.edges('|Z').chamfer(chamfer_distance)

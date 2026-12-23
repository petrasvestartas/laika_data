import cadquery as cq

outer_size = 60.0
length = 80.0
wall_thickness = 2.0
rib_height = 5.0
rib_width = 10.0
rib_length = 40.0
chamfer_size = 1.0
hole_diameter = 2.5
countersink_diameter = 4.0
countersink_angle = 82.0
hole_spacing = 25.0
hole_positions = [(-hole_spacing, 0), (0, 0), (hole_spacing, 0)]

result = (
    cq.Workplane("XY")
    .rect(outer_size, outer_size)
    .extrude(length)
    .shell(-wall_thickness)
    .faces("<Z")
    .edges()
    .chamfer(chamfer_size)
    .faces("<X")
    .workplane()
    .rect(rib_width, rib_length)
    .extrude(rib_height, combine=True)
    .faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .cskHole(hole_diameter, countersink_diameter, countersink_angle)
)

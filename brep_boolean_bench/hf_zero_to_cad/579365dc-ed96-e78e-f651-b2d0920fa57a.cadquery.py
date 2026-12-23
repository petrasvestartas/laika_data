import cadquery as cq

jaw_length = 80
jaw_height = 20
jaw_thickness = 10
tip_radius = 6
fillet_radius = 2
chamfer_distance = 0.4
through_hole_diameter = 4
counterbore_diameter = 8
counterbore_depth = 4
hole_x_offset = 30
slot_width = 6
slot_center_x = 45
rib_width = 4
rib_height = 12
rib_thickness = 4
rib_center_x = 60

base_jaw = (
    cq.Workplane("XY")
    .polyline([(0, 0), (jaw_length - tip_radius, 0)])
    .threePointArc((jaw_length, jaw_height / 2), (jaw_length - tip_radius, jaw_height))
    .lineTo(0, jaw_height)
    .close()
    .extrude(jaw_thickness)
    .edges()
    .fillet(fillet_radius)
)

jaw_with_slot = (
    base_jaw
    .faces(">Z")
    .workplane()
    .center(slot_center_x, 0)
    .rect(slot_width, jaw_height)
    .cutBlind(jaw_thickness + 0.1)
)

rib = (
    cq.Workplane("XY")
    .center(rib_center_x, 0)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

assembled = jaw_with_slot.union(rib)

assembled = assembled.edges("|Z").chamfer(chamfer_distance)

result = (
    assembled
    .faces(">Z")
    .workplane()
    .center(hole_x_offset, 0)
    .cboreHole(through_hole_diameter, counterbore_diameter, counterbore_depth)
)

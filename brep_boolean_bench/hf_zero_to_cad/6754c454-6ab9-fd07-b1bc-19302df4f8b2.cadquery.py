import cadquery as cq

# Parameters
plate_length = 70.0
plate_width = 50.0
plate_thickness = 8.0
mount_hole_diameter = 6.0
mount_hole_offset = 10.0
slot_length = 30.0
slot_width = 5.0
rib_width = 6.0
rib_length = 40.0
rib_height = 4.0
rib_spacing = 20.0
cylinder_diameter = 18.0
cylinder_height = 12.0
chamfer_ratio = 0.57735
chamfer_distance = plate_thickness * chamfer_ratio

# Base plate with holes, slot, and chamfer
base = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
    .faces(">Z").workplane()
    .rect(plate_length - 2 * mount_hole_offset, plate_width - 2 * mount_hole_offset, forConstruction=True)
    .vertices()
    .hole(mount_hole_diameter)
    .faces(">Z").workplane()
    .center(0, 0)
    .rect(slot_length, slot_width)
    .cutBlind(plate_thickness)
    .edges("|Z").chamfer(chamfer_distance)
)

# Add ribs on the underside
base = (
    base
    .faces("<Z").workplane()
    .center(0, rib_spacing / 2)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
    .faces("<Z").workplane()
    .center(0, -rib_spacing / 2)
    .rect(rib_width, rib_length)
    .extrude(rib_height)
)

# Add central raised cylinder on top
result = (
    base
    .faces(">Z").workplane()
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

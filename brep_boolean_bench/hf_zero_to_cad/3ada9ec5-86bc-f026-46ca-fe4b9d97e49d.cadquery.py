import cadquery as cq

plate_length = 70.0
plate_width = 40.0
plate_thickness = 8.0
rib_length = 50.0
rib_width = 12.0
rib_height = 4.0
slot_length = 55.0
slot_width = 6.0
chamfer_dist = 1.5
mount_hole_dia = 4.0
mount_hole_spacing = 30.0
mount_hole_offset = 10.0
reinforcement_height = 3.0
reinforcement_thickness = 2.0

base = (
    cq.Workplane('XY')
    .box(plate_length, plate_width, plate_thickness, centered=(True, True, False))
    .translate((0, 0, plate_thickness / 2))
)

rib = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(rib_length, rib_width)
    .extrude(rib_height)
    .translate((0, 0, plate_thickness + rib_height / 2))
)

reinforcement = (
    cq.Workplane('XY')
    .center(0, -plate_width / 2 + reinforcement_thickness / 2)
    .rect(plate_length, reinforcement_thickness)
    .extrude(reinforcement_height)
    .translate((0, 0, plate_thickness + reinforcement_height / 2))
)

combined = base.union(rib).union(reinforcement)

pre_chamfer = combined.faces('>Z').edges().chamfer(chamfer_dist)

slot_solid = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(slot_length, slot_width)
    .extrude(plate_thickness + rib_height + 2)
    .translate((0, 0, (plate_thickness + rib_height) / 2))
)

mount_hole_solid = (
    cq.Workplane('XY')
    .pushPoints([
        (-mount_hole_spacing / 2, -mount_hole_offset),
        (mount_hole_spacing / 2, -mount_hole_offset),
        (-mount_hole_spacing / 2, plate_width / 2 - mount_hole_offset),
        (mount_hole_spacing / 2, plate_width / 2 - mount_hole_offset)
    ])
    .circle(mount_hole_dia / 2)
    .extrude(plate_thickness + rib_height + 2)
    .translate((0, 0, (plate_thickness + rib_height) / 2))
)

result = pre_chamfer.cut(slot_solid).cut(mount_hole_solid)

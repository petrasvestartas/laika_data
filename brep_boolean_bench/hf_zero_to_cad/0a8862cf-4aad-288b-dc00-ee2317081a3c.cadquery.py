import cadquery as cq

guide_length = 80
outer_radius = 15
wall_thickness = 2
flange_height = 10
flange_radius = 25
mount_hole_dia = 8
fillet_radius = 2
chamfer_distance = 1
slot_width = 4
slot_depth = guide_length / 2

profile = (
    cq.Workplane('XZ')
    .lineTo(outer_radius, 0)
    .lineTo(outer_radius, guide_length - fillet_radius)
    .threePointArc((flange_radius - fillet_radius, guide_length), (flange_radius, guide_length))
    .lineTo(flange_radius, guide_length + flange_height)
    .lineTo(0, guide_length + flange_height)
    .close()
)

solid = profile.revolve()

hollow = solid.shell(-wall_thickness)

with_hole = hollow.faces('>Z').workplane().hole(mount_hole_dia)

chamfered = with_hole.edges('<Z').chamfer(chamfer_distance)

slot_center = flange_radius / 2
result = (
    chamfered.faces('>Z')
    .workplane()
    .center(slot_center, 0)
    .rect(slot_width, guide_length)
    .cutBlind(-wall_thickness)
)
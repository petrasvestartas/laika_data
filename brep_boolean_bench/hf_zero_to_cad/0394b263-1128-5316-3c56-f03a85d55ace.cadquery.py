import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
recess_radius = 12.0
recess_depth = 4.0
gusset_width = 30.0
gusset_height = 15.0
chamfer_size = 1.0
mount_hole_dia = 5.0
mount_hole_offset_x = 30.0
mount_hole_offset_y = 20.0
rib_width = 10.0
rib_length = 40.0
rib_height = 2.0
fillet_radius = 0.5

half_len = plate_length / 2.0
half_wid = plate_width / 2.0

mount_pts = [
    (mount_hole_offset_x, mount_hole_offset_y),
    (mount_hole_offset_x, -mount_hole_offset_y),
    (-mount_hole_offset_x, mount_hole_offset_y),
    (-mount_hole_offset_x, -mount_hole_offset_y)
]

base = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

top_gusset = (
    cq.Workplane('XY')
    .polyline([(-gusset_width/2, 0), (gusset_width/2, 0), (0, gusset_height)])
    .close()
    .extrude(plate_thickness)
    .translate((0, half_wid, 0))
)

bottom_gusset = (
    cq.Workplane('XY')
    .polyline([(-gusset_width/2, 0), (gusset_width/2, 0), (0, -gusset_height)])
    .close()
    .extrude(plate_thickness)
    .translate((0, -half_wid, 0))
)

result = base.union(top_gusset).union(bottom_gusset)

result = (
    result
    .faces('>Z')
    .workplane()
    .circle(recess_radius)
    .cutBlind(-recess_depth)
)

result = (
    result
    .faces('>Z')
    .workplane()
    .pushPoints(mount_pts)
    .hole(mount_hole_dia)
)

rib = (
    cq.Workplane('XY')
    .rect(rib_width, rib_length)
    .extrude(rib_height)
    .translate((0, 0, plate_thickness))
)

result = result.union(rib).edges('|Z').chamfer(chamfer_size)

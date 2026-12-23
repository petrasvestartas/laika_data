import cadquery as cq

plate_width = 80
plate_height = 40
plate_thickness = 5
corner_cut_size = 10
central_hole_diameter = 12
mount_hole_diameter = 4
mount_hole_offset = 15
rib_width = 8
rib_height = 12
rib_thickness = 5
chamfer_distance = 1

base = (
    cq.Workplane("XY")
    .rect(plate_width, plate_height)
    .extrude(plate_thickness)
)

corner_cut = (
    cq.Workplane("XY")
    .rect(corner_cut_size, corner_cut_size)
    .translate((plate_width/2 - corner_cut_size/2, plate_height/2 - corner_cut_size/2, 0))
    .extrude(plate_thickness)
)

corner_cuts = (
    corner_cut
    .union(corner_cut.mirror(mirrorPlane="YZ"))
    .union(corner_cut.mirror(mirrorPlane="XZ"))
    .union(corner_cut.mirror(mirrorPlane="XZ").mirror(mirrorPlane="YZ"))
)

base = base.cut(corner_cuts)

base = (
    base
    .faces("<Z")
    .workplane()
    .hole(central_hole_diameter)
)

mount_hole = (
    cq.Workplane("XY")
    .circle(mount_hole_diameter/2)
    .extrude(plate_thickness + 2)
)

mount_positions = [
    (0, plate_height/2 - mount_hole_offset, 0),
    (0, -plate_height/2 + mount_hole_offset, 0),
    (plate_width/2 - mount_hole_offset, 0, 0),
    (-plate_width/2 + mount_hole_offset, 0, 0),
]

mount_cuts = cq.Workplane("XY")
for pos in mount_positions:
    mount_cuts = mount_cuts.union(mount_hole.translate(pos))

base = base.cut(mount_cuts)

rib = (
    cq.Workplane("XY")
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

rib1 = rib.translate((-plate_width/4, 0, -plate_thickness/2 - rib_thickness/2))
rib2 = rib.translate(( plate_width/4, 0, -plate_thickness/2 - rib_thickness/2))

base = base.union(rib1).union(rib2)

result = base.faces(">Z").edges().chamfer(chamfer_distance)

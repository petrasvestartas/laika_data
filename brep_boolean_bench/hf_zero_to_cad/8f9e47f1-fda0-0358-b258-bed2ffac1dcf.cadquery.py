import cadquery as cq

arm_length = 80
arm_width = 20
arm_height = 12
wall_thickness = 2
small_hole_dia = 4
counterbore_dia = 8
counterbore_depth = 6
chamfer_size = 1
slot_width = 6
rib_width = 4
rib_length_factor = 0.8
rib_height = 2
mount_hole_dia = 5
mount_hole_spacing = 30
mount_hole_offset = 10

result = (
    cq.Workplane("XY")
    .box(arm_length, arm_width, arm_height)
    .shell(wall_thickness)
)

result = result.edges().chamfer(chamfer_size)

result = (
    result
    .faces(">X")
    .workplane()
    .hole(small_hole_dia)
)

result = (
    result
    .faces(">X")
    .workplane()
    .hole(counterbore_dia, counterbore_depth)
)

result = (
    result
    .faces(">Y")
    .workplane()
    .center(0, 0)
    .rect(slot_width, arm_length)
    .cutBlind(wall_thickness)
)

mount_z_positions = [ -mount_hole_spacing/2, mount_hole_spacing/2 ]
result = (
    result
    .faces("<Y")
    .workplane()
    .pushPoints([(0, z) for z in mount_z_positions])
    .hole(mount_hole_dia)
)

rib_length = arm_length * rib_length_factor
rib = (
    cq.Workplane("XY")
    .rect(rib_width, rib_length)
    .extrude(rib_height)
    .translate((0, 0, arm_height/2 + rib_height/2))
)
result = result.union(rib)

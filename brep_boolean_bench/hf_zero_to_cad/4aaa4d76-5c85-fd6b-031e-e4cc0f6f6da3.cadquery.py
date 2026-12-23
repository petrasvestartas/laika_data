
import cadquery as cq

# Parameters
box_length = 80.0
box_width = 50.0
box_height = 30.0
wall_thickness = 2.0
chamfer_size = 1.0
cable_hole_diameter = 6.0
cable_hole_spacing = 15.0
cable_hole_offset_x = 0.0
cable_hole_offset_z = -5.0
tab_length = 15.0
tab_width = 10.0
mount_hole_diameter = 4.0
mount_hole_spacing = 30.0
mount_hole_offset_y = 5.0
latch_width = 20.0
latch_depth = 5.0
rib_height = 4.0
rib_length = box_length - 8.0
rib_width = box_width - 8.0

# Base hollow box with outer chamfer
result = (
    cq.Workplane('XY')
    .box(box_length, box_width, box_height)
    .edges().chamfer(chamfer_size)
    .shell(-wall_thickness)
)

# Cable entry holes on -Y face
cable_points = [
    (cable_hole_offset_x, cable_hole_offset_z - cable_hole_spacing/2),
    (cable_hole_offset_x, cable_hole_offset_z + cable_hole_spacing/2)
]
result = (
    result
    .faces("<Y")
    .workplane()
    .pushPoints(cable_points)
    .hole(cable_hole_diameter, depth=wall_thickness*2)
)

# Mounting tabs on +X and -X faces with holes
for direction in ('>X', '<X'):
    result = (
        result
        .faces(direction)
        .workplane()
        .rect(tab_width, tab_length)
        .extrude(wall_thickness)
    )
    result = (
        result
        .faces(direction)
        .workplane()
        .center(0, -mount_hole_spacing/2)
        .hole(mount_hole_diameter)
        .center(0, mount_hole_spacing)
        .hole(mount_hole_diameter)
    )

# Internal rib on top interior (extrude downward from +Z outer face)
result = (
    result
    .faces('>Z')
    .workplane(offset=-wall_thickness)
    .rect(rib_length, rib_width)
    .extrude(-rib_height)
)

# Latch cutout on +Y face
result = (
    result
    .faces('>Y')
    .workplane()
    .rect(latch_width, latch_depth)
    .cutBlind(-wall_thickness*2)
)

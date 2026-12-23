import cadquery as cq

arm_length = 80.0
arm_width = 30.0
arm_thickness = 8.0
rib_thickness = 4.0
rib_height = 5.0
rib_offset = 5.0
rib_clearance = 5.0
set_screw_diameter = 5.0
counterbore_diameter = 8.0
counterbore_depth = 4.0
mounting_hole_diameter = 6.0
mounting_hole_offset = 10.0
slot_width = 4.0
slot_length = 20.0
slot_offset = 0.0
chamfer_size = 0.8

# Base plate
base = (
    cq.Workplane('XY')
    .rect(arm_length, arm_width)
    .extrude(arm_thickness)
)

# Cable slot cut through the thickness
base = (
    base.faces('>Z')
    .workplane()
    .center(slot_offset, 0)
    .rect(slot_length, slot_width)
    .cutBlind(-arm_thickness)
)

rib_length = arm_length - 2 * rib_clearance
# First rib (bottom side)
rib1 = (
    base.faces('>Z')
    .workplane()
    .center(0, -arm_width/2 + rib_offset + rib_thickness/2)
    .rect(rib_length, rib_thickness)
    .extrude(rib_height)
)
# Second rib (top side)
rib2 = (
    base.faces('>Z')
    .workplane()
    .center(0, arm_width/2 - rib_offset - rib_thickness/2)
    .rect(rib_length, rib_thickness)
    .extrude(rib_height)
)

# Combine base with ribs
result = base.union(rib1).union(rib2)

# Counterbore set screw at centre of top surface
result = (
    result.faces('>Z')
    .workplane()
    .center(0, 0)
    .cboreHole(set_screw_diameter, arm_thickness, counterbore_diameter, counterbore_depth)
)

# Mounting holes on bottom face
mount_pts = [
    (-arm_length/2 + mounting_hole_offset, -arm_width/2 + mounting_hole_offset),
    ( arm_length/2 - mounting_hole_offset,  arm_width/2 - mounting_hole_offset)
]
result = (
    result.faces('<Z')
    .workplane()
    .pushPoints(mount_pts)
    .hole(mounting_hole_diameter)
)

# Chamfer outer edges for safety
result = result.edges('|Z').chamfer(chamfer_size)

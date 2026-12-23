import cadquery as cq
arm_length = 80.0
arm_width = 20.0
arm_thickness = 8.0
key_slot_width = 12.0
key_slot_depth = arm_thickness
clearance_hole_diameter = 6.0
clearance_hole_offset = 40.0
fillet_radius = 2.0
chamfer_distance = 1.0
rib_height = 2.0
rib_width = arm_width * 0.6
profile = (
    cq.Workplane('XY')
    .lineTo(arm_length - arm_width/2, 0)
    .threePointArc((arm_length, arm_width/2), (arm_length - arm_width/2, arm_width))
    .lineTo(0, arm_width)
    .close()
)
solid = profile.extrude(arm_thickness)
slot = (
    cq.Workplane('XY')
    .center(arm_length * 0.25, arm_width/2)
    .rect(key_slot_width, key_slot_depth)
    .extrude(arm_thickness + 1)
)
solid = solid.cut(slot)
hole = (
    cq.Workplane('XY')
    .center(clearance_hole_offset, arm_width/2)
    .circle(clearance_hole_diameter/2)
    .extrude(arm_thickness + 1)
)
solid = solid.cut(hole)
solid = solid.edges("|X").fillet(fillet_radius)
solid = solid.faces("<X").edges().chamfer(chamfer_distance)
rib = (
    cq.Workplane('XY')
    .center(arm_length/2, arm_width/2)
    .rect(rib_width, arm_width*0.1)
    .extrude(rib_height)
)
solid = solid.union(rib)
result = solid
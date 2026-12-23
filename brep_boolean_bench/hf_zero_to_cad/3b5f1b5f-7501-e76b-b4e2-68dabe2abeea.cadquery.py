import cadquery as cq
core_width = 70.0
core_thickness = 15.0
arm_length = 25.0
hole_diameter = 12.0
fillet_radius = 2.0
chamfer_distance = 1.0
rib_width = 15.0
rib_thickness = 5.0
rib_depth = core_thickness * 0.6
offset = core_width / 2 + arm_length / 2
central = cq.Workplane('XY').rect(core_width, core_width).extrude(core_thickness)
right_arm = (cq.Workplane('XY')
    .rect(arm_length, core_width)
    .extrude(core_thickness)
    .translate((core_width/2 + arm_length/2, 0, 0)))
left_arm = (cq.Workplane('XY')
    .rect(arm_length, core_width)
    .extrude(core_thickness)
    .translate((-core_width/2 - arm_length/2, 0, 0)))
top_arm = (cq.Workplane('XY')
    .rect(core_width, arm_length)
    .extrude(core_thickness)
    .translate((0, core_width/2 + arm_length/2, 0)))
bottom_arm = (cq.Workplane('XY')
    .rect(core_width, arm_length)
    .extrude(core_thickness)
    .translate((0, -core_width/2 - arm_length/2, 0)))
base = central.union(right_arm).union(left_arm).union(top_arm).union(bottom_arm)
result = (base
    .faces('>Z').workplane()
    .pushPoints([(offset, 0), (-offset, 0), (0, offset), (0, -offset)])
    .hole(hole_diameter)
    .edges('|Z').fillet(fillet_radius)
    .edges().chamfer(chamfer_distance)
    .faces('>Z').workplane()
    .pushPoints([(offset/2, 0), (-offset/2, 0), (0, offset/2), (0, -offset/2)])
    .rect(rib_width, rib_thickness)
    .cutBlind(-rib_depth)
)

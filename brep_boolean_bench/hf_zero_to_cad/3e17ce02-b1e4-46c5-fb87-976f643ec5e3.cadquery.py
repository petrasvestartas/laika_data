import cadquery as cq

arm_length = 80.0
arm_thickness = 10.0
arm_width = 20.0
notch_width = 6.0
notch_height = 4.0
rib_thickness = 3.0
rib_height = 4.0
rib_positions = [0.33, 0.66]

groove_radius = 2.0
chamfer_size = 1.0
mount_hole_dia = 4.0
mount_hole_spacing = 30.0
fillet_radius = 0.5

# base rectangular arm extending along X
result = cq.Workplane('YZ').rect(arm_thickness, arm_width).extrude(arm_length)

# side notch pocket on positive Y face
result = (
    result.faces('>Y')
    .workplane()
    .center(-arm_length/4, 0)
    .rect(notch_width, notch_height)
    .cutBlind(-arm_thickness/2)
)

# ribs on top surface (+Z)
rib_solid = (
    result.faces('>Z')
    .workplane()
    .pushPoints([(arm_length * p, 0) for p in rib_positions])
    .rect(rib_thickness, arm_thickness)
    .extrude(rib_height)
)
result = result.union(rib_solid)

# curved sweep groove cut
path_pts = [(0, 0), (arm_length*0.4, arm_width*0.1), (arm_length*0.7, -arm_width*0.1), (arm_length, 0)]
path_wire = cq.Workplane('XZ').spline(path_pts).wire()
sweep_groove = cq.Workplane('XZ').circle(groove_radius).sweep(path_wire)
result = result.cut(sweep_groove)

# chamfer on end (+X) face
result = result.faces('>X').edges().chamfer(chamfer_size)

# mounting holes on negative X face
hole_positions = [(-mount_hole_spacing/2, 0), (mount_hole_spacing/2, 0)]
result = (
    result.faces('<X')
    .workplane()
    .pushPoints(hole_positions)
    .hole(mount_hole_dia)
)

# small fillet on internal edges of notch
result = result.edges('>Y and |Z').fillet(fillet_radius)

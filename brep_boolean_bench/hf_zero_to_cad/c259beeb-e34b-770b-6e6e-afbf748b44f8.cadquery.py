import cadquery as cq

arm_length = 80.0
arm_width = 12.0
arm_thickness = 8.0
collar_outer_diameter = 30.0
collar_thickness = 20.0
flange_width = 10.0
flange_thickness = 6.0
hole_diameter = 8.0
rib_height = 4.0
rib_width = 3.0
rib_spacing = 12.0
chamfer_size = 1.0
bolt_hole_diameter = 4.0
bolt_hole_offset = 12.0
pocket_length = 30.0
pocket_width = 6.0
pocket_depth = 4.0

arm = cq.Workplane("XY").rect(arm_width, arm_thickness).extrude(arm_length)
collar = cq.Workplane("XY").circle(collar_outer_diameter/2).extrude(collar_thickness).translate((0,0,arm_length))
flange_outer_diameter = collar_outer_diameter + 2*flange_width
flange = cq.Workplane("XY").circle(flange_outer_diameter/2).extrude(flange_thickness).translate((0,0,arm_length+collar_thickness))
result = arm.union(collar).union(flange)
rib_count = int((arm_length-10)//rib_spacing)
for i in range(rib_count):
    rib = cq.Workplane("XY").rect(rib_width, rib_height).extrude(arm_thickness/2).translate((0, arm_thickness/4, 5+i*rib_spacing))
    result = result.union(rib)
result = result.faces("<Y").workplane().rect(pocket_length, pocket_width).cutBlind(pocket_depth)
result = result.faces(">Z").workplane().hole(hole_diameter)
bolt_points = [(-bolt_hole_offset,0),(bolt_hole_offset,0),(0,-bolt_hole_offset),(0,bolt_hole_offset)]
result = result.faces(">Z").workplane().pushPoints(bolt_points).hole(bolt_hole_diameter)
result = result.faces(">Z").edges().chamfer(chamfer_size)

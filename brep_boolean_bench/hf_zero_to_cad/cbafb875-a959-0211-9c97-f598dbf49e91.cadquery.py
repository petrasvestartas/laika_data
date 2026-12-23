import cadquery as cq
import math
arm_length = 80.0
arm_width = 12.0
arm_thickness = 6.0
amplitude = 10.0
cycles = 2
chamfer_dist = 2.0
mount_hole_dia = 8.0
base_width = 30.0
base_length = 20.0
base_thickness = 8.0
slot_width = 4.0
slot_depth = arm_thickness / 2.0
tip_length = 5.0
num_points = 50
x_vals = [i * arm_length / (num_points - 1) for i in range(num_points)]
points = [(x, amplitude * math.sin(2 * math.pi * cycles * x / arm_length)) for x in x_vals]
path = cq.Workplane('XY').spline(points).wire()
arm_profile = cq.Workplane('YZ').rect(arm_thickness, arm_width)
arm = arm_profile.sweep(path)
tip_cap = cq.Workplane('XY').box(tip_length, arm_width, arm_thickness).translate((arm_length, 0, 0))
tip_cap = tip_cap.edges().chamfer(chamfer_dist)
arm = arm.union(tip_cap)
base = cq.Workplane('XY').rect(base_width, base_length).extrude(base_thickness)
base = base.workplane(offset=base_thickness).hole(mount_hole_dia)
assembly = arm.union(base)
mid_x = arm_length / 2.0
slot_cut = (cq.Workplane('YZ')
            .transformed(offset=(mid_x, 0, 0))
            .rect(slot_width, arm_thickness)
            .extrude(-slot_depth))
result = assembly.cut(slot_cut)

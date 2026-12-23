import cadquery as cq
arm_length=70;arm_width=20;arm_thickness=10;notch_width=8;notch_depth=5
profile_points=[(0,0),(arm_length,0),(arm_length,arm_width-notch_depth),(arm_length-notch_width,arm_width),(0,arm_width)]
arm=cq.Workplane('XY').polyline(profile_points).close().extrude(arm_thickness)
grip=cq.Workplane('XZ').center(arm_length-15, arm_thickness/2).circle(8).extrude(30).translate((0,-5,0))
result=arm.cut(grip)

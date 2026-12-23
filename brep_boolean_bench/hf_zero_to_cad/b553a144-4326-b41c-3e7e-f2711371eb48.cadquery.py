import cadquery as cq

jaw_length = 80.0
jaw_height = 30.0
jaw_thickness = 10.0
wall_thickness = 2.0

outer = cq.Workplane('XY').rect(jaw_length, jaw_thickness).extrude(jaw_height).translate((jaw_length/2, 0, 0))
result = outer.shell(-wall_thickness)

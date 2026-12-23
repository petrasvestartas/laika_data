import cadquery as cq
cover_length=70.0
cover_width=50.0
cover_height=8.0
wall_thickness=1.5
base=cq.Workplane('XY').rect(cover_length,cover_width).extrude(cover_height)
shell=base.shell(-wall_thickness)
result=shell

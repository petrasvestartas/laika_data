import cadquery as cq
length=80.0
outer_diameter=30.0
wall_thickness=5.0
fillet_radius=5.0
base=cq.Workplane('XY').circle(outer_diameter/2).extrude(length)
shelled=base.shell(wall_thickness)
result=shelled.fillet(fillet_radius)

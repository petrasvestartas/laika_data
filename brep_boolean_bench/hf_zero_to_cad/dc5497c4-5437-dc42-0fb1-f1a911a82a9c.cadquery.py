import cadquery as cq

outer_radius = 30.0
total_height = 80.0
wall_thickness = 3.0
groove_depth = 4.0
groove_width = 20.0
fillet_radius = 2.0
vent_hole_diameter = 3.0
vent_hole_count = 12
chamfer_distance = 0.8

base = cq.Workplane('XY').circle(outer_radius).extrude(total_height)
shell = base.shell(-wall_thickness)
# Recessed groove on top surface
grooved = (
    shell
    .faces('+Z').first().workplane()
    .center(0, 0)
    .rect(groove_width, groove_depth)
    .cutBlind(groove_depth)
    .edges()
    .chamfer(chamfer_distance)
)
# Fillet on top edge
filleted = grooved.faces('+Z').first().edges().fillet(fillet_radius)
# Vent holes on top surface arranged in a circle
vented = (
    filleted
    .faces('+Z').first().workplane()
    .polarArray(radius=outer_radius - wall_thickness - 1, startAngle=0, count=vent_hole_count, angle=360)
    .hole(vent_hole_diameter)
)
result = vented

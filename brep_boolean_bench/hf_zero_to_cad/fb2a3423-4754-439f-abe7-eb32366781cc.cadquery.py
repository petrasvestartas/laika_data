import cadquery as cq
import math
outer_radius = 45.0
hub_thickness = 10.0
central_hole_dia = 10.0
fillet_radius = 2.0
mount_hole_dia = 5.0
countersink_angle = 45.0
countersink_dia = 8.0
num_mount_holes = 6
mount_hole_distance = outer_radius - 5.0
rib_width = 5.0
rib_height = outer_radius - central_hole_dia/2 - 5.0
rib_thickness = 3.0
base_support_radius = outer_radius + 10.0
base_thickness = 4.0
chamfer_distance = 1.0
hub = (
    cq.Workplane('XY')
    .circle(outer_radius)
    .extrude(hub_thickness)
)
hub = hub.faces('>Z').workplane().hole(central_hole_dia)
hub = hub.faces('>Z').edges().fillet(fillet_radius)
mount_points = [(mount_hole_distance * math.cos(math.radians(a)), mount_hole_distance * math.sin(math.radians(a))) for a in range(0, 360, int(360/num_mount_holes))]
hub = hub.faces('>Z').workplane().pushPoints(mount_points).cskHole(mount_hole_dia, countersink_angle, countersink_dia)
rib = (
    cq.Workplane('XY')
    .polarArray(radius=(central_hole_dia/2 + outer_radius) / 2, count=4, startAngle=0, angle=360)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)
hub = hub.union(rib)
hub = hub.faces('<Z').workplane().circle(base_support_radius).extrude(-base_thickness)
hub = hub.edges('<Z').chamfer(chamfer_distance)
result = hub
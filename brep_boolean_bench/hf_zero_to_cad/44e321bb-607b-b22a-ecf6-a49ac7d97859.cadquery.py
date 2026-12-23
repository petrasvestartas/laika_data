import cadquery as cq
import math

plate_diameter = 80.0
plate_thickness = 5.0
lip_width = 8.0
lip_height = 2.5
lip_fillet_radius = 2.0
boss_outer_radius = 12.0
boss_inner_radius = 8.0
boss_height = 6.0
central_hole_diameter = 6.0
mount_hole_diameter = 5.0
mount_hole_radius = 30.0
rib_width = 4.0
rib_thickness = 2.0
rib_height = plate_thickness
slot_length = 60.0
slot_width = 5.0
edge_chamfer = 0.5

base = cq.Workplane('XY').circle(plate_diameter/2).extrude(plate_thickness)

rib_solid = cq.Workplane('XY').rect(rib_width, rib_thickness).extrude(rib_height)
points = []
num_ribs = 6
radius_ribs = (plate_diameter/2) - rib_width
for i in range(num_ribs):
    angle = math.radians(i * 360 / num_ribs)
    points.append((radius_ribs * math.cos(angle), radius_ribs * math.sin(angle)))

ribs = cq.Workplane('XY')
for pt in points:
    ribs = ribs.union(rib_solid.translate((pt[0], pt[1], 0)))

result = base.union(ribs)

result = result.faces('>Z').workplane().center(0,0).rect(slot_length, slot_width).cutBlind(-plate_thickness)

lip = (cq.Workplane('XY')
    .circle((plate_diameter/2) + lip_width)
    .extrude(lip_height)
    .translate((0,0,plate_thickness))
)

result = result.union(lip)

result = result.edges('|Z').fillet(lip_fillet_radius)

boss_profile = (cq.Workplane('XZ')
    .polyline([
        (boss_inner_radius, plate_thickness),
        (boss_inner_radius, plate_thickness + boss_height),
        (boss_outer_radius, plate_thickness + boss_height),
        (boss_outer_radius, plate_thickness)
    ])
    .close()
    .revolve()
)

result = result.union(boss_profile)

result = result.faces('>Z').workplane().hole(central_hole_diameter)

mount_points = [(mount_hole_radius,0), (-mount_hole_radius,0), (0,mount_hole_radius), (0,-mount_hole_radius)]
result = result.faces('>Z').workplane().pushPoints(mount_points).hole(mount_hole_diameter)

result = result.edges('|Z').chamfer(edge_chamfer)

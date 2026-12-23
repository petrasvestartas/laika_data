import cadquery as cq
import math
outer_diameter = 80.0
plate_thickness = 8.0
rib_height = 4.0
rib_width = 6.0
central_hole_diameter = 12.0
m4_hole_diameter = 4.0
m4_hole_count = 6
m4_hole_radius = 30.0
chamfer_distance = 0.5
tab_length = 20.0
tab_width = 12.0
base = cq.Workplane('XY').circle(outer_diameter/2).extrude(plate_thickness)
rib_profile = (cq.Workplane('XZ')
    .moveTo(outer_diameter/2, 0)
    .lineTo(outer_diameter/2 + rib_width, 0)
    .lineTo(outer_diameter/2 + rib_width, rib_height)
    .lineTo(outer_diameter/2, rib_height)
    .close())
rib = rib_profile.revolve(360)
base_with_rib = base.union(rib)
# mounting tabs
tab_positions = [
    (outer_diameter/2 + tab_length/2, 0),
    (-(outer_diameter/2 + tab_length/2), 0),
    (0, outer_diameter/2 + tab_length/2),
    (0, -(outer_diameter/2 + tab_length/2))
]
tabs = (cq.Workplane('XY')
    .pushPoints(tab_positions)
    .rect(tab_length, tab_width)
    .extrude(plate_thickness))
part = base_with_rib.union(tabs)
# central through hole
central_cut = (cq.Workplane('XY')
    .circle(central_hole_diameter/2)
    .extrude(plate_thickness + rib_height))
part = part.cut(central_cut)
# M4 clearance holes pattern
points = []
for i in range(m4_hole_count):
    angle = 2*math.pi*i/m4_hole_count
    points.append((m4_hole_radius*math.cos(angle), m4_hole_radius*math.sin(angle)))
part = (part
    .faces('>Z')
    .workplane()
    .pushPoints(points)
    .hole(m4_hole_diameter))
# chamfer outer edges
part = part.edges('|Z').chamfer(chamfer_distance)
result = part
import cadquery as cq
import math
total_length = 80.0
core_radius = 12.0
wall_thickness = 2.0
corrugation_amplitude = 4.0
corrugation_count = 6
flange_height = 8.0
flange_radius = 30.0
boss_radius = 14.0
boss_height = 12.0
chamfer_length = 1.0
hole_radius = 2.0
rib_width = 4.0
rib_thickness = 4.0
step = total_length / corrugation_count
radius0 = core_radius + wall_thickness + corrugation_amplitude * math.sin(0)
wp = cq.Workplane('XY').circle(radius0)
for i in range(1, corrugation_count + 1):
    radius = core_radius + wall_thickness + corrugation_amplitude * math.sin(math.pi * i / corrugation_count)
    wp = wp.workplane(offset=step).circle(radius)
bellows = wp.loft()
flange = cq.Workplane('XY').workplane(offset=total_length).circle(flange_radius).extrude(flange_height)
hole_points = []
for n in range(4):
    angle = n * math.pi/2
    r = flange_radius * 0.6
    hole_points.append((r * math.cos(angle), r * math.sin(angle)))
flange = flange.faces('>Z').workplane().pushPoints(hole_points).hole(hole_radius)
central_boss = cq.Workplane('XY').circle(boss_radius).extrude(boss_height)
central_boss = central_boss.faces('>Z').workplane().hole(hole_radius*3, depth=8.0)
joined = bellows.union(flange).union(central_boss)
outer_max_radius = core_radius + wall_thickness + corrugation_amplitude
rib = (
    cq.Workplane('YZ')
    .box(rib_thickness, rib_width, step*0.8)
    .translate((outer_max_radius, 0, total_length/2))
)
joined = joined.union(rib)
result = joined.edges('>Z').chamfer(chamfer_length)

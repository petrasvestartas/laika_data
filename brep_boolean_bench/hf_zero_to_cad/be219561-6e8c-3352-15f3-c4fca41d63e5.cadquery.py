import cadquery as cq
import math
gear_outer_radius = 40.0
gear_inner_radius = 30.0
gear_width = 10.0
num_teeth = 20
tooth_depth = gear_outer_radius - gear_inner_radius
boss_radius = 10.0
boss_height = 8.0
hole_radius = 3.0
hole_count = 4
chamfer_size = 0.5
half_angle = math.radians(360.0/num_teeth/2.0)
inner_r = gear_inner_radius
outer_r = gear_outer_radius
p0 = (inner_r*math.cos(-half_angle), inner_r*math.sin(-half_angle))
p1 = (outer_r*math.cos(-half_angle), outer_r*math.sin(-half_angle))
p2 = (outer_r*math.cos(half_angle), outer_r*math.sin(half_angle))
p3 = (inner_r*math.cos(half_angle), inner_r*math.sin(half_angle))
tooth_profile = [p0, p1, p2, p3]
base = cq.Workplane('XY').circle(gear_inner_radius).extrude(gear_width)
tooth = (cq.Workplane('XY')
    .polyline(tooth_profile)
    .close()
    .extrude(gear_width)
)
teeth = [tooth.rotate((0,0,0), (0,0,1), i*360.0/num_teeth) for i in range(num_teeth)]
gear = base
for t in teeth:
    gear = gear.union(t)
boss = cq.Workplane('XY').circle(boss_radius).extrude(boss_height)
gear = gear.union(boss)
# through holes pattern
hole = cq.Workplane('XY').circle(hole_radius).extrude(gear_width+2)
hole_positions = [((hole_radius+5)*math.cos(math.radians(i*360/hole_count)), (hole_radius+5)*math.sin(math.radians(i*360/hole_count))) for i in range(hole_count)]
holes = [hole.translate((x, y, 0)) for (x, y) in hole_positions]
hole_body = holes[0]
for h in holes[1:]:
    hole_body = hole_body.union(h)
gear = gear.cut(hole_body)
gear = gear.edges('|Z').chamfer(chamfer_size)
result = gear
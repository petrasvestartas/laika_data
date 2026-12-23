import cadquery as cq
import math
plate_length = 80
plate_width = 80
plate_thickness = 5
octagon_flat_dia = 30
chamfer_dist = 2
hole_diameter = 5
hole_count = 10
hole_pattern_radius = 30
rib_width = 6
rib_extra_height = 2
rib_offset = 20
boss_diameter = 8
boss_height = 3
boss_offset = 10
octagon_radius = octagon_flat_dia / (2 * math.cos(math.pi/8))
# Base plate with central octagonal cutout
result = (cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
    .faces('>Z')
    .workplane()
    .polygon(8, octagon_radius)
    .cutBlind(-plate_thickness)
)
# Radial pattern of holes
points = [(hole_pattern_radius*math.cos(2*math.pi*i/hole_count),
           hole_pattern_radius*math.sin(2*math.pi*i/hole_count))
          for i in range(hole_count)]
result = result.faces('>Z').workplane().pushPoints(points).hole(hole_diameter)
# Chamfer outer vertical edges of the plate
result = result.edges('|Z').chamfer(chamfer_dist)
# Reinforcement ribs intersecting the plate
rib_length = plate_length - 2 * rib_offset
rib1 = (cq.Workplane('XY')
    .rect(rib_width, rib_length)
    .extrude(plate_thickness + rib_extra_height))
result = result.union(rib1)
rib2 = (cq.Workplane('XY')
    .rect(rib_width, rib_length)
    .rotate((0,0,0), (0,0,1), 90)
    .extrude(plate_thickness + rib_extra_height))
result = result.union(rib2)
# Corner mounting bosses intersecting the plate
corner_coords = [
    ( plate_length/2 - boss_offset,  plate_width/2 - boss_offset),
    (-plate_length/2 + boss_offset,  plate_width/2 - boss_offset),
    (-plate_length/2 + boss_offset, -plate_width/2 + boss_offset),
    ( plate_length/2 - boss_offset, -plate_width/2 + boss_offset)
]
for x, y in corner_coords:
    boss = (cq.Workplane('XY')
        .center(x, y)
        .circle(boss_diameter/2)
        .extrude(plate_thickness + boss_height))
    result = result.union(boss)

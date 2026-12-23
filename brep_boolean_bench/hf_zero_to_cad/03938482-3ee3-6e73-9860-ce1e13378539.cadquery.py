import cadquery as cq
import math

outer_diameter = 80.0
outer_radius = outer_diameter / 2.0
plate_thickness = 8.0
boss_diameter = 20.0
boss_radius = boss_diameter / 2.0
boss_height = 4.0
slot_width = 5.0
slot_length = outer_radius - (boss_radius + 2.0)
chamfer_distance = 2.0
mount_hole_diameter = 6.0
mount_hole_offset = 15.0
rib_width = 6.0
rib_height = 2.0
rib_length = outer_radius - boss_radius - 5.0

# Base plate approximated as 32‑sided polygon for manufacturable edges
base_plate = cq.Workplane('XY').polygon(32, outer_diameter).extrude(plate_thickness)
# Central raised boss on top of plate
central_boss = (
    cq.Workplane('XY')
    .transformed(offset=(0, 0, plate_thickness))
    .circle(boss_radius)
    .extrude(boss_height)
)
result = base_plate.union(central_boss)
# 45‑degree chamfer on outer vertical edges
result = result.edges('|Z').chamfer(chamfer_distance)
# Radial slots
slot_profile = (
    cq.Workplane('XY')
    .rect(slot_width, slot_length)
    .translate((0, boss_radius + 2.0 + slot_length / 2.0))
    .extrude(plate_thickness + 1.0)
)
for angle in [0, 90, 180, 270]:
    rotated_slot = slot_profile.rotate((0, 0, 0), (0, 0, 1), angle)
    result = result.cut(rotated_slot)
# Mounting holes around outer edge
hole_distance = outer_radius - mount_hole_offset
hole_points = []
for angle_deg in [45, 135, 225, 315]:
    rad = math.radians(angle_deg)
    x = hole_distance * math.cos(rad)
    y = hole_distance * math.sin(rad)
    hole_points.append((x, y))
result = result.faces('>Z').workplane().pushPoints(hole_points).hole(mount_hole_diameter)
# Reinforcement ribs radiating from boss
for angle in [0, 90, 180, 270]:
    rib = (
        cq.Workplane('XY')
        .rect(rib_width, rib_length)
        .translate((0, boss_radius + rib_width/2.0 + rib_length/2.0))
        .extrude(rib_height)
        .rotate((0,0,0), (0,0,1), angle)
    )
    result = result.union(rib)
# Small fillet on top edge of boss for safety
result = result.edges('>Z').fillet(0.5)

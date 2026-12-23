import cadquery as cq
import math
BS = cq.selectors.BoxSelector
outer_diameter = 80
washer_thickness = 8
draft_angle = -5
central_hole_diameter = 20
slot_length = 30
slot_width = 5
slot_offset_from_edge = 10
number_of_slots = 6
outer_fillet_radius = 1
boss_diameter = 12
boss_height = 2

base = (cq.Workplane("XY")
        .circle(outer_diameter/2)
        .extrude(washer_thickness, taper=draft_angle)
        .edges()
        .fillet(outer_fillet_radius))

boss = (cq.Workplane("XY")
        .circle(boss_diameter/2)
        .extrude(boss_height))

combined = base.union(boss)

combined = combined.faces(">Z").workplane().hole(central_hole_diameter)

slot_center_radius = outer_diameter/2 - slot_offset_from_edge - slot_width/2
points = []
for i in range(number_of_slots):
    angle = math.radians(i * 360.0 / number_of_slots)
    points.append((slot_center_radius*math.cos(angle), slot_center_radius*math.sin(angle)))

combined = (combined.faces(">Z").workplane()
           .pushPoints(points)
           .rect(slot_width, slot_length)
           .cutBlind(-(washer_thickness + boss_height)))

result = combined
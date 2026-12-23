import cadquery as cq
import math
outer_diameter = 80.0
inner_diameter = 30.0
thickness = 10.0
slot_width = 5.0
slot_depth = 15.0
num_slots = 8
fillet_radius = 2.0
mount_hole_diameter = 4.0
key_notch_width = 6.0
key_notch_depth = 4.0
rib_width = 8.0
rib_height = 4.0
rib_thickness = 3.0
outer_radius = outer_diameter/2
inner_radius = inner_diameter/2
base = cq.Workplane("XY").circle(outer_radius).extrude(thickness)
base = base.faces(">Z").workplane().hole(inner_diameter)
mount_pts = []
for i in range(4):
    angle = math.radians(45 + i*90)
    r = (inner_radius + outer_radius)/2
    mount_pts.append((r*math.cos(angle), r*math.sin(angle)))
base = base.faces(">Z").workplane().pushPoints(mount_pts).hole(mount_hole_diameter)
base = base.faces(">Z").edges().fillet(fillet_radius)
key_notch = cq.Workplane("XY").center(outer_radius - key_notch_depth/2, 0).box(key_notch_depth, key_notch_width, thickness)
base = base.cut(key_notch)
rib = cq.Workplane("XY").center(inner_radius + rib_thickness/2, 0).box(rib_thickness, rib_width, rib_height)
base = base.union(rib)
slot = cq.Workplane("XY").center(outer_radius - slot_depth/2, 0).box(slot_depth, slot_width, thickness)
slots = slot
for i in range(1, num_slots):
    rot = slot.rotate((0,0,0), (0,0,1), i*360/num_slots)
    slots = slots.union(rot)
base = base.cut(slots)
result = base
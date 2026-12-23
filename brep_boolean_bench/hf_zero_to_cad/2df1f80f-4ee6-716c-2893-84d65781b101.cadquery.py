import cadquery as cq
import math

outer_diameter = 80.0
gear_thickness = 15.0
wall_thickness = 4.0
bore_diameter = 20.0
num_teeth = 20
tooth_height = 6.0
chamfer_distance = 0.5
vent_slot_length = 30.0
vent_slot_width = 5.0
num_vent_slots = 6

gear_body = cq.Workplane('XY').circle(outer_diameter / 2).extrude(gear_thickness)

inner_radius = bore_diameter / 2 + wall_thickness
pitch_deg = 360.0 / num_teeth
tooth_width = inner_radius * math.radians(pitch_deg) * 0.6

single_tooth = (
    cq.Workplane('XY')
    .center(inner_radius + tooth_height / 2, 0)
    .rect(tooth_height, tooth_width)
    .extrude(gear_thickness)
    .val()
)

teeth_wp = cq.Workplane('XY').add(single_tooth)
for i in range(1, num_teeth):
    angle = i * pitch_deg
    rotated = cq.Workplane('XY').add(single_tooth).rotate((0, 0, 0), (0, 0, 1), angle).val()
    teeth_wp = teeth_wp.union(rotated)
teeth_union = teeth_wp.val()

gear_body = gear_body.union(teeth_union)

central_bore = cq.Workplane('XY').circle(bore_diameter / 2).extrude(gear_thickness).val()
gear_body = gear_body.cut(central_bore)

slot_center_radius = outer_diameter / 2 - wall_thickness / 2
single_slot = (
    cq.Workplane('XY')
    .center(slot_center_radius, 0)
    .rect(vent_slot_width, vent_slot_length)
    .extrude(gear_thickness)
    .val()
)

slots_wp = cq.Workplane('XY').add(single_slot)
for i in range(1, num_vent_slots):
    angle = i * (360.0 / num_vent_slots)
    rotated_slot = cq.Workplane('XY').add(single_slot).rotate((0, 0, 0), (0, 0, 1), angle).val()
    slots_wp = slots_wp.union(rotated_slot)
slots_union = slots_wp.val()

gear_body = gear_body.cut(slots_union)

result = gear_body.shell(-wall_thickness)
result = result.edges().chamfer(chamfer_distance)

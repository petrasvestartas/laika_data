import cadquery as cq
import math

wheel_outer_diameter = 80.0
hub_diameter = 30.0
wheel_thickness = 10.0
tooth_height = 5.0
num_teeth = 14
fillet_radius = 2.0
mount_hole_diameter = 5.0
mount_hole_offset = 12.0
slot_width = 10.0
slot_length = 30.0

outer_radius = wheel_outer_diameter / 2.0
hub_radius = hub_diameter / 2.0

base = cq.Workplane('XY').circle(outer_radius).extrude(wheel_thickness)
hub = cq.Workplane('XY').circle(hub_radius).extrude(wheel_thickness)
wheel = base.union(hub).edges().fillet(fillet_radius)

wheel = (
    wheel
    .faces('>Z')
    .workplane()
    .polarArray(radius=mount_hole_offset, count=4, startAngle=0, angle=360)
    .hole(mount_hole_diameter)
)

pitch = math.pi * wheel_outer_diameter / num_teeth
tooth_width = pitch * 0.6

wheel = (
    wheel
    .faces('>Z')
    .workplane()
    .polarArray(radius=outer_radius - tooth_height / 2.0, count=num_teeth, startAngle=0, angle=360)
    .rect(tooth_width, tooth_height)
    .cutBlind(wheel_thickness)
)

slot_center = outer_radius - slot_length / 2.0 - 5.0
wheel = (
    wheel
    .faces('>Z')
    .workplane()
    .center(slot_center, 0)
    .rect(slot_width, slot_length)
    .cutBlind(wheel_thickness)
)

result = wheel
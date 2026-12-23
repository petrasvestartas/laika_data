import cadquery as cq
import math

module = 2.5
teeth_number = 24
pressure_angle_deg = 20
pressure_angle = math.radians(pressure_angle_deg)
gear_thickness = 8.0
hub_diameter = 30.0
bore_diameter = 10.0
key_width = 6.0
key_thickness = 4.0
counterbore_diameter = 8.0
counterbore_depth = 4.0
mount_hole_diameter = 4.0
mount_hole_count = 6
mount_hole_radius = 50.0
chamfer_distance = 0.5

pitch_diameter = module * teeth_number
pitch_radius = pitch_diameter / 2.0
addendum = module
dedendum = 1.25 * module
root_radius = pitch_radius - dedendum

tooth_pitch = 2 * math.pi * pitch_radius / teeth_number
tooth_thickness = tooth_pitch / 2.0

base_body = (
    cq.Workplane("XY")
    .circle(root_radius)
    .extrude(gear_thickness)
)

single_tooth = (
    cq.Workplane("XY")
    .rect(tooth_thickness, gear_thickness)
    .extrude(addendum)
    .translate((root_radius, 0, 0))
)

gear = base_body
for i in range(teeth_number):
    angle = i * 360.0 / teeth_number
    tooth = single_tooth.rotate((0, 0, 0), (0, 0, 1), angle)
    gear = gear.union(tooth)

gear = gear.edges(">Z").chamfer(chamfer_distance)

gear = gear.cut(cq.Workplane("XY").circle(hub_diameter/2).extrude(gear_thickness))
gear = gear.cut(cq.Workplane("XY").circle(bore_diameter/2).extrude(gear_thickness))

gear = (
    gear
    .workplane(offset=gear_thickness)
    .polarArray(mount_hole_radius, 0, 360, mount_hole_count)
    .hole(mount_hole_diameter)
)

gear = (
    gear
    .workplane(offset=gear_thickness)
    .rect(key_width, key_thickness)
    .cutBlind(gear_thickness)
)

counterbore = (
    cq.Workplane("XY")
    .center(0,0)
    .circle(counterbore_diameter/2)
    .extrude(counterbore_depth)
)

result = gear.cut(counterbore)

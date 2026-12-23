import cadquery as cq
import math
gear_outer_diameter = 80.0
gear_inner_diameter = 40.0
gear_thickness = 10.0
rim_height = 5.0
num_teeth = 22
tooth_radial_depth = 6.0
circumference = math.pi * gear_inner_diameter
tooth_width = (circumference / num_teeth) * 0.6
chamfer_size = 1.0
base_ring = (
    cq.Workplane("XY")
    .circle(gear_outer_diameter / 2)
    .circle(gear_inner_diameter / 2)
    .extrude(gear_thickness)
)
rim = (
    base_ring
    .faces(">Z")
    .workplane()
    .circle(gear_outer_diameter / 2)
    .extrude(rim_height)
)
gear_body = base_ring.union(rim)
teeth_cut = (
    gear_body
    .faces(">Z")
    .workplane()
    .polarArray(radius=gear_inner_diameter/2 + tooth_radial_depth/2, startAngle=0, angle=360, count=num_teeth)
    .rect(tooth_width, tooth_radial_depth)
    .cutBlind(-gear_thickness - rim_height)
)
result = (
    teeth_cut
    .edges("|Z")
    .chamfer(chamfer_size)
)

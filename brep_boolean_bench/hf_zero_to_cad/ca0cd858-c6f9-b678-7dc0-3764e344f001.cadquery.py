import cadquery as cq

gear_outer_dia = 80.0
gear_inner_dia = 50.0
gear_thickness = 12.0
teeth_count = 20
tooth_radial_depth = 5.0
tooth_width = 5.0
bearing_hole_dia = 6.0
bearing_hole_count = 6
bearing_hole_radius = gear_outer_dia / 2 - 8.0
bore_dia = 20.0
bevel_depth = 1.0

gear = (
    cq.Workplane("XY")
    .circle(gear_outer_dia / 2)
    .circle(gear_inner_dia / 2)
    .extrude(gear_thickness)
)

gear = (
    gear.faces(">Z")
    .workplane()
    .circle((gear_outer_dia / 2) - bevel_depth)
    .cutBlind(-bevel_depth)
)

gear = (
    gear.faces(">Z")
    .workplane()
    .polarArray(count=teeth_count, radius=gear_inner_dia / 2 - tooth_radial_depth / 2, startAngle=0, angle=360)
    .rect(tooth_width, tooth_radial_depth)
    .cutBlind(-gear_thickness)
)

gear = (
    gear.faces(">Z")
    .workplane()
    .polarArray(count=bearing_hole_count, radius=bearing_hole_radius, startAngle=0, angle=360)
    .hole(bearing_hole_dia)
)

gear = (
    gear.faces(">Z")
    .workplane()
    .hole(bore_dia)
)

result = gear
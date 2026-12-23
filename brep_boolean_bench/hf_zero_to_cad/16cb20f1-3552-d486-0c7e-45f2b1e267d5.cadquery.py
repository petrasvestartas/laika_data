import cadquery as cq

base_radius_bottom = 30.0
base_radius_middle = 35.0
base_radius_top = 32.0
height_middle = 20.0
height_top = 40.0
lip_height = 5.0
lip_extension = 5.0
chamfer_distance = 1.0
bolt_hole_diameter = 5.0
bolt_pattern_radius = 20.0
bolt_count = 6
bolt_depth = height_top + lip_height + 5.0

main_body = (
    cq.Workplane('XY')
    .circle(base_radius_bottom)
    .workplane(offset=height_middle).circle(base_radius_middle)
    .workplane(offset=height_top - height_middle).circle(base_radius_top)
    .loft(combine=True)
)

lip = (
    cq.Workplane('XY')
    .workplane(offset=height_top).circle(base_radius_top)
    .workplane(offset=lip_height).circle(base_radius_top + lip_extension)
    .loft(combine=True)
)

assembly = main_body.union(lip)
assembly = assembly.edges().chamfer(chamfer_distance)

bolts = (
    cq.Workplane('XY')
    .polarArray(radius=bolt_pattern_radius, count=bolt_count, startAngle=0, angle=360)
    .circle(bolt_hole_diameter/2)
    .extrude(bolt_depth)
)

result = assembly.cut(bolts)

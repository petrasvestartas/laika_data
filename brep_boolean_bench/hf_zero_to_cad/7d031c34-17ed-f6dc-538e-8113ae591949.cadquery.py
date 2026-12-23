import cadquery as cq
outer_radius = 45.0
outer_thickness = 10.0
hub_radius = 12.0
hub_thickness = 6.0
rim_thickness = 2.0
central_hole_diameter = 8.0
bolt_hole_diameter = 4.0
bolt_hole_count = 6
bolt_hole_radius = 8.0
chamfer_distance = 0.5
groove_radius = 38.0
groove_depth = 2.0
bolt_angle = 360.0 / bolt_hole_count
profile = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    .lineTo(0, hub_thickness)
    .lineTo(hub_radius, hub_thickness)
    .threePointArc(((hub_radius + outer_radius) / 2, hub_thickness + rim_thickness), (outer_radius, hub_thickness + rim_thickness))
    .lineTo(outer_radius, outer_thickness)
    .lineTo(0, outer_thickness)
    .close()
)
flywheel = profile.revolve()
flywheel = flywheel.cut(
    cq.Workplane('XY')
    .circle(central_hole_diameter / 2)
    .extrude(outer_thickness * 2)
)
flywheel = flywheel.edges().chamfer(chamfer_distance)
flywheel = (
    flywheel.workplane(offset=hub_thickness/2)
    .polarArray(radius=bolt_hole_radius, angle=bolt_angle, count=bolt_hole_count, startAngle=0)
    .hole(bolt_hole_diameter)
)
flywheel = (
    flywheel.workplane(offset=-outer_thickness/2)
    .circle(groove_radius)
    .cutBlind(groove_depth)
)
result = flywheel
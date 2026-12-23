import cadquery as cq

cup_height = 60.0
cup_outer_radius = 30.0
wall_thickness = 3.0
hole_radius = 8.0
chamfer_distance = 1.0

profile = (
    cq.Workplane('XZ')
    .moveTo(cup_outer_radius - wall_thickness, 0)
    .lineTo(cup_outer_radius - wall_thickness, cup_height)
    .lineTo(cup_outer_radius, cup_height)
    .lineTo(cup_outer_radius, 0)
    .close()
)
cup = profile.revolve()

hole_prism = (
    cq.Workplane('XY')
    .center(cup_outer_radius - wall_thickness/2, 0)
    .polygon(5, hole_radius)
    .extrude(2 * cup_outer_radius)
)

cup = cup.cut(hole_prism)

cup = cup.faces('>Z').edges().first().chamfer(chamfer_distance)

result = cup
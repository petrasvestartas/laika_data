import cadquery as cq

outer_radius = 20.0
wall_thickness = 3.0
inner_radius = outer_radius - wall_thickness
chute_length = 80.0
groove_depth = 0.8
groove_width = 2.0
groove_turns = 3
sensor_hole_diameter = 4.0
sensor_hole_depth = 5.0
counterbore_diameter = 8.0
counterbore_depth = 6.0
chamfer_size = 0.5

base = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(chute_length)
    .shell(-wall_thickness)
)

groove_cut = (
    base
    .faces(">Z")
    .workplane()
    .transformed(offset=(inner_radius - groove_depth / 2, 0, 0))
    .rect(groove_width, groove_depth)
    .twistExtrude(chute_length, 360 * groove_turns, combine='cut')
)

hole_x = outer_radius - wall_thickness / 2
hole_z = chute_length / 2

counterbore_cyl = (
    cq.Workplane("YZ")
    .center(0, 0)
    .circle(counterbore_diameter / 2)
    .extrude(wall_thickness + 0.5)
    .translate((hole_x, 0, hole_z))
)

sensor_cyl = (
    cq.Workplane("YZ")
    .center(0, 0)
    .circle(sensor_hole_diameter / 2)
    .extrude(wall_thickness + counterbore_depth + sensor_hole_depth + 0.5)
    .translate((hole_x, 0, hole_z))
)

hole_cut = groove_cut.cut(counterbore_cyl).cut(sensor_cyl)

result = (
    hole_cut
    .faces(">Z")
    .edges()
    .chamfer(chamfer_size)
)

import cadquery as cq

# parameters
outer_side = 14.0
wall_thickness = 1.0
inner_side = outer_side - 2 * wall_thickness
tube_center_radius = 30.0
chamfer_size = 0.5
hole_diameter = 4.0
cylinder_extrude_len = outer_side * 2

# outer solid torus with square cross-section
outer = (
    cq.Workplane("XY")
    .moveTo(tube_center_radius, 0)
    .rect(outer_side, outer_side)
    .revolve(360, combine=True)
)

# inner solid torus for hollow
inner = (
    cq.Workplane("XY")
    .moveTo(tube_center_radius, 0)
    .rect(inner_side, inner_side)
    .revolve(360, combine=True)
)

# hollow tube
hollow = outer.cut(inner)

# holes: radial cylinders intersecting wall
hole1 = (
    cq.Workplane("YZ")
    .center(tube_center_radius, 0)
    .circle(hole_diameter / 2)
    .extrude(cylinder_extrude_len)
)

hole2 = (
    cq.Workplane("YZ")
    .center(-tube_center_radius, 0)
    .circle(hole_diameter / 2)
    .extrude(cylinder_extrude_len)
)

result = (
    hollow
    .cut(hole1)
    .cut(hole2)
    .edges()
    .chamfer(chamfer_size)
)

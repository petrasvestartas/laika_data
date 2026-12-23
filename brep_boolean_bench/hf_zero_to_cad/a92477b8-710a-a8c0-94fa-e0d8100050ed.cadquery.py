import cadquery as cq

# Parameters
rail_outer_radius = 30.0
rail_inner_radius = 25.0
groove_width = 8.0
groove_depth = 3.0
flange_thickness = 4.0
flange_length = 20.0
rail_length = 80.0
chamfer_distance = 1.0
pilot_hole_dia = 2.0
pilot_hole_angle_increment = 30.0
number_of_holes = int(360 / pilot_hole_angle_increment)

# Base hollow cylinder
outer_cyl = cq.Workplane('XY').circle(rail_outer_radius).extrude(rail_length)
inner_cyl = cq.Workplane('XY').circle(rail_inner_radius).extrude(rail_length)
result = outer_cyl.cut(inner_cyl)

# Groove cut on outer surface
groove = (
    cq.Workplane('XY')
    .box(groove_width, groove_depth, rail_length)
    .translate((rail_outer_radius - groove_depth / 2, 0, rail_length / 2))
)
result = result.cut(groove)

# Mounting flange overlapping the outer cylinder for solid fusion
flange = (
    cq.Workplane('XY')
    .box(flange_length, flange_thickness, rail_length)
    .translate((-flange_length / 2, rail_outer_radius - flange_thickness / 2, rail_length / 2))
)
result = result.union(flange)

# Chamfer on all vertical edges to bevel underside
result = result.edges("|Z").chamfer(chamfer_distance)

# Pilot holes patterned around outer perimeter including flange
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .polarArray(rail_outer_radius + flange_thickness / 2, 0, 360, number_of_holes)
    .hole(pilot_hole_dia)
)

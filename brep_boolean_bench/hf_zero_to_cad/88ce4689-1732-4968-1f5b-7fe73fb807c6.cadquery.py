import cadquery as cq

bracket_length = 80
bracket_width = 40
bracket_thickness = 8
cavity_depth = 30
cavity_width = 20
cavity_height = 15
wall_thickness = 4
mount_hole_dia = 6
mount_hole_spacing = 30
rib_width = 6
rib_height = 4
rib_length = 12
chamfer_size = 2
fillet_radius = 1.5

base = cq.Workplane('XY').rect(bracket_length, bracket_width).extrude(bracket_thickness)

hole_y = 0
hole_x1 = -mount_hole_spacing/2
hole_x2 = mount_hole_spacing/2
base = (base.faces('>Z')
            .workplane()
            .pushPoints([(hole_x1, hole_y), (hole_x2, hole_y)])
            .hole(mount_hole_dia))

rib_spacing = bracket_length/4
rib_positions = [(-bracket_length/2 + rib_spacing*i, 0) for i in range(1,4)]
base = (base.faces('>Z')
            .workplane()
            .pushPoints(rib_positions)
            .rect(rib_width, rib_length)
            .extrude(rib_height))

cavity_origin_x = bracket_thickness/2 - wall_thickness
cavity_origin_y = -cavity_width/2
cavity = (base.faces('>X')
            .workplane(origin=(cavity_origin_x, cavity_origin_y, 0))
            .rect(cavity_width, cavity_height)
            .cutBlind(-cavity_depth))

cavity = cavity.edges('|Z and >X').chamfer(chamfer_size)

result = cavity.edges('|Z and (>X or <X or >Y or <Y or >Z or <Z)').fillet(fillet_radius)

import cadquery as cq

corner_len = 80
leg_thickness = 10
fillet_radius = 2
pilot_hole_dia = 4
pilot_hole_spacing = 12
pilot_hole_margin = 10
num_holes = 4
pocket_width = 30
pocket_height = 20
pocket_depth = 5

inner_corner_x = corner_len/2 - leg_thickness/2
inner_corner_y = corner_len/2 - leg_thickness/2

horizontal_points = [(inner_corner_x - pilot_hole_margin - i*pilot_hole_spacing, inner_corner_y) for i in range(num_holes)]
vertical_points = [(inner_corner_x, inner_corner_y - pilot_hole_margin - i*pilot_hole_spacing) for i in range(num_holes)]
all_points = horizontal_points + vertical_points

leg1 = cq.Workplane('XY').box(corner_len, leg_thickness, leg_thickness)
leg2 = cq.Workplane('XY').box(leg_thickness, corner_len, leg_thickness).translate((corner_len/2 - leg_thickness/2, corner_len/2 - leg_thickness/2, 0))
corner = leg1.union(leg2)

corner = corner.fillet(fillet_radius)

pocket_center_x = inner_corner_x - pocket_width/2
pocket_center_y = inner_corner_y - pocket_height/2
corner = (
    corner
    .faces('>Z')
    .workplane()
    .center(pocket_center_x, pocket_center_y)
    .rect(pocket_width, pocket_height)
    .cutBlind(pocket_depth)
)

corner = (
    corner
    .faces('>Z')
    .workplane()
    .pushPoints(all_points)
    .hole(pilot_hole_dia, depth=leg_thickness)
)

result = corner
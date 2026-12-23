import cadquery as cq

bracket_length = 70.0
bracket_width = 40.0
bracket_thickness = 8.0
boss_diameter = 20.0
boss_height = 12.0
hole_diameter = 6.0
hole_spacing = 30.0
chamfer_radius = 0.8
rib_thickness = 2.0
rib_height = 4.0
rib_spacing = 12.0
notch_width = 15.0
notch_depth = 4.0

result = cq.Workplane('XY').rect(bracket_length, bracket_width).extrude(bracket_thickness)
result = result.faces('>Y').edges().fillet(chamfer_radius)

boss_center_x = -bracket_length/2 + boss_diameter/2
result = result.faces('>Z').workplane().center(boss_center_x, 0).circle(boss_diameter/2).extrude(boss_height)

notch_center_y = bracket_width/2 - notch_depth/2
result = result.faces('>Y').workplane().center(0, notch_center_y).rect(notch_width, notch_depth).cutBlind(notch_depth)
result = result.faces('>Y').workplane().center(0, notch_center_y + notch_depth/2).circle(notch_width/2).cutBlind(notch_depth/2)

rib_start_x = -bracket_length/2 + rib_spacing
rib_end_x = bracket_length/2 - rib_spacing
num_ribs = int((rib_end_x - rib_start_x) / rib_spacing) + 1
for i in range(num_ribs):
    x = rib_start_x + i * rib_spacing
    rib = cq.Workplane('XY').rect(rib_thickness, bracket_width - 2*notch_depth).extrude(rib_height).translate((x, 0, bracket_thickness))
    result = result.union(rib)

hole_y = -bracket_width/2 + 12.0
hole_x_start = -hole_spacing
hole_positions = [(hole_x_start + i*hole_spacing, hole_y) for i in range(3)]
result = result.faces('>Z').workplane().pushPoints(hole_positions).hole(hole_diameter)

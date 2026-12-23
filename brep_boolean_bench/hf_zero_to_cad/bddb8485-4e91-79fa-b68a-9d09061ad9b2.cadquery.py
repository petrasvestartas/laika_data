import cadquery as cq
overall_length = 100
overall_width = 30
overall_height = 10
wall_thickness = 2
bearing_track_width = 12
bearing_track_depth = 4
hole_diameter = 4
hole_spacing = 20
chamfer_size = 0.5
slot_width = 3
slot_spacing = 20
slot_depth = overall_height / 2

base = cq.Workplane('YZ').sketch().rect(overall_width, overall_height).finalize().extrude(overall_length)

groove = cq.Workplane('YZ').box(overall_length, bearing_track_width, bearing_track_depth).translate((overall_length/2, 0, wall_thickness + bearing_track_depth/2))
base = base.cut(groove)

slot_count = int((overall_length - 2*slot_spacing) / slot_spacing) + 1
base = base.faces('>Z').workplane().rarray(slot_spacing, 0, slot_count, 1, center=True).rect(slot_width, slot_depth).cutBlind(-slot_depth)

hole_count = int((overall_length - 2*hole_spacing) / hole_spacing) + 1
base = base.faces('>Z').workplane().rarray(hole_spacing, 0, hole_count, 1, center=True).hole(hole_diameter)

result = base.edges('>X or <X or >Y or <Y').chamfer(chamfer_size)

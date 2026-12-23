import cadquery as cq
import math
frame_thickness = 10
leg_width = 30
leg_length = 60
overall_size = leg_width + leg_length
corner_radius = 8
pocket_diameter = 20
pocket_depth = frame_thickness - 2
hole_diameter = 8
hole_depth = frame_thickness - 2
hole_spacing = 20
chamfer_angle = 30
chamfer_distance = frame_thickness * math.tan(math.radians(chamfer_angle))
base_block = cq.Workplane('XY').box(overall_size, overall_size, frame_thickness)
cutout = cq.Workplane('XY').center(leg_width/2, leg_width/2).box(leg_length, leg_length, frame_thickness)
l_shape = base_block.cut(cutout)
chamfered = l_shape.edges("|Z").chamfer(chamfer_distance)
# circular pocket at inner corner
pocket = chamfered.faces('>Z').workplane().center(leg_width/2, leg_width/2).circle(pocket_diameter/2).cutBlind(pocket_depth)
# blind tapped holes on each leg
hole_positions = [(leg_width/2, leg_length - hole_spacing), (leg_length - hole_spacing, leg_width/2)]
result = pocket.faces('>Z').workplane().pushPoints(hole_positions).circle(hole_diameter/2).cutBlind(hole_depth)

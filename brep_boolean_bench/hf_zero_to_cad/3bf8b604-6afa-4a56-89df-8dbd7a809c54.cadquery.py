import cadquery as cq

plate_length = 80.0
plate_width = 60.0
plate_thickness = 5.0
lip_width = 8.0
lip_height = 10.0
overlap = 0.5
chamfer_size = 1.0
hole_diameter = 4.0
hole_spacing_x = 40.0
hole_spacing_y = 30.0
boss_diameter = 5.0
pocket_width = plate_length * 0.5
pocket_depth = plate_width * 0.4
pocket_thickness = 2.0

base_plate = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_thickness)

rib = cq.Workplane("XY").rect(plate_length, lip_width).extrude(lip_height)
rib = rib.translate((0, plate_width/2 + lip_width/2, plate_thickness - overlap))

result = base_plate.union(rib)

hole_x_positions = [-hole_spacing_x/2, hole_spacing_x/2]
hole_y_positions = [-hole_spacing_y/2, hole_spacing_y/2]
points = [(x, y) for x in hole_x_positions for y in hole_y_positions]
result = result.faces(">Z").workplane().pushPoints(points).hole(hole_diameter)

result = result.faces(">Z").edges().chamfer(chamfer_size)

result = result.faces("<Z").workplane().rect(pocket_width, pocket_depth).cutBlind(-pocket_thickness)

boss = cq.Workplane("XY").center(plate_length/2 - boss_diameter, plate_width/2 - boss_diameter).circle(boss_diameter/2).extrude(plate_thickness + lip_height)
boss = boss.translate((0, 0, -overlap))
result = result.union(boss)

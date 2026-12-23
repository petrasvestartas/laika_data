import cadquery as cq

plate_length = 100
plate_width = 80
plate_thickness = 5
cavity_length = 70
cavity_width = 40
cavity_corner_radius = 5
cavity_depth = plate_thickness - 1
wall_thickness = 3
mount_hole_diameter = 5
mount_hole_offset_x = 10
mount_hole_offset_y = 10
rib_width = 6
rib_height = 3
rib_spacing_x = (plate_length - 2 * wall_thickness - 2 * rib_width) / 2
rib_spacing_y = (plate_width - 2 * wall_thickness - 2 * rib_width) / 2
boss_diameter = 15
boss_height = 4
chamfer_size = 0.5

base = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_thickness)

cavity_sketch = cq.Sketch().rect(cavity_length, cavity_width, mode='a').circle(cavity_corner_radius, mode='s')
base = base.faces('>Z').workplane().placeSketch(cavity_sketch).cutBlind(-cavity_depth)

x_offset = plate_length / 2 - mount_hole_offset_x
y_offset = plate_width / 2 - mount_hole_offset_y
hole_positions = [
    ( x_offset,  y_offset),
    ( x_offset, -y_offset),
    (-x_offset,  y_offset),
    (-x_offset, -y_offset)
]
base = base.faces('>Z').workplane().pushPoints(hole_positions).hole(mount_hole_diameter)

center_offset_x = wall_thickness + rib_width / 2 + rib_spacing_x / 2
center_offset_y = wall_thickness + rib_width / 2 + rib_spacing_y / 2
rib_positions = [
    ( sx, sy )
    for sx in ( center_offset_x, -center_offset_x )
    for sy in ( center_offset_y, -center_offset_y )
]
base = base.faces('<Z').workplane().pushPoints(rib_positions).rect(rib_width, rib_width).extrude(rib_height)

base = base.faces('>Z').workplane().circle(boss_diameter / 2).extrude(boss_height)

base = base.edges('|Z').chamfer(chamfer_size)

result = base
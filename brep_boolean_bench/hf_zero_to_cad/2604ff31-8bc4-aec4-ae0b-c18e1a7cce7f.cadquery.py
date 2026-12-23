import cadquery as cq

rail_length = 80.0
rail_width = 30.0
rail_thickness = 8.0
keyway_width = 6.0
keyway_depth = 4.0
keyway_offset_from_front = 20.0
chamfer_distance = 2.0
rib_width = 5.0
rib_height = 2.0
rib_spacing = 12.0
mount_hole_diameter = 5.0
mount_hole_offset = 12.0

base = cq.Workplane("XY").rect(rail_length, rail_width).extrude(rail_thickness)

keyway_x = rail_length/2 - keyway_offset_from_front
keyway_cut = (
    cq.Workplane("XY")
    .workplane(offset=rail_thickness)
    .center(keyway_x, 0)
    .rect(keyway_width, keyway_depth)
    .extrude(-keyway_depth)
)
result = base.cut(keyway_cut)

rib_count = int((rail_length - 2*keyway_offset_from_front) // rib_spacing)
rib_positions = [(-rail_length/2 + keyway_offset_from_front + i*rib_spacing) for i in range(1, rib_count+1)]
for x in rib_positions:
    rib = (
        cq.Workplane("XY")
        .workplane(offset=rail_thickness)
        .center(x, 0)
        .rect(rib_width, rail_width - 2*mount_hole_offset)
        .extrude(rib_height)
    )
    result = result.union(rib)

hole_x_positions = [-rail_length/2 + mount_hole_offset, rail_length/2 - mount_hole_offset]
hole_y_positions = [-rail_width/2 + mount_hole_offset, rail_width/2 - mount_hole_offset]
points = [(x, y) for x in hole_x_positions for y in hole_y_positions]
result = result.faces(">Z").workplane().pushPoints(points).hole(mount_hole_diameter)

result = result.faces(">X").edges().chamfer(chamfer_distance)

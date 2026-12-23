import cadquery as cq

bracket_width = 50
bracket_height = 30
bracket_thickness = 10
rib_radius = 7
fillet_radius = 3
hole_diameter = 6
hole_offset_from_left = 20
mount_hole_diameter = 4
mount_offset_y = 5
mount_offset_from_edge = 15
pocket_width = 20
pocket_depth = 2
chamfer_distance = 1

rect_solid = cq.Workplane("XY").box(bracket_width, bracket_height, bracket_thickness)
rib_solid = (cq.Workplane("XY")
            .center(-bracket_width/2 + rib_radius, 0)
            .circle(rib_radius)
            .extrude(bracket_thickness))
result = rect_solid.union(rib_solid)

hole_center_x = -bracket_width/2 + hole_offset_from_left
result = result.faces(">Z").workplane().center(hole_center_x, 0).hole(hole_diameter)

mount_x_left = -bracket_width/2 + mount_offset_from_edge
mount_x_right = bracket_width/2 - mount_offset_from_edge
mount_y = bracket_height/2 - mount_offset_y
result = result.faces(">Z").workplane().pushPoints([(mount_x_left, mount_y), (mount_x_right, mount_y)]).hole(mount_hole_diameter)

result = result.faces(">Z").workplane().center(0, 0).rect(pocket_width, bracket_height - 20).cutBlind(pocket_depth)

result = result.faces(">Z").edges().fillet(fillet_radius)
result = result.edges("|Z").chamfer(chamfer_distance)

import cadquery as cq

block_width = 80.0
block_height = 60.0
block_thickness = 15.0
boss_diameter = 30.0
boss_height = 12.0
countersink_hole_diameter = 6.0
countersink_head_diameter = 12.0
countersink_angle = 82.0
hole_radius_from_center = 25.0
countersink_depth = block_thickness + boss_height
boss_fillet_radius = 3.0
chamfer_distance = 1.5
rib_thickness = 5.0
rib_height = 40.0
rib_depth = 6.0
rib_spacing = 30.0
mount_hole_diameter = 4.0
mount_hole_offset = 10.0
pocket_width = 20.0
pocket_height = 15.0
pocket_depth = 8.0
inner_pocket_width = 30.0
inner_pocket_height = 20.0
inner_pocket_depth = 6.0

base = cq.Workplane("XY").rect(block_width, block_height).extrude(block_thickness)

boss = cq.Workplane("XY").circle(boss_diameter / 2).extrude(boss_height).translate((0, 0, block_thickness))

result = base.union(boss)

hole_positions = [(hole_radius_from_center, 0), (-hole_radius_from_center, 0), (0, hole_radius_from_center), (0, -hole_radius_from_center)]
result = result.faces(">Z").workplane().pushPoints(hole_positions).cskHole(countersink_hole_diameter, countersink_head_diameter, countersink_angle, countersink_depth)

result = result.faces(">Z").edges().fillet(boss_fillet_radius)

result = result.edges("|Z").chamfer(chamfer_distance)

for sign in (1, -1):
    if sign == 1:
        tx = block_width / 2
    else:
        tx = -block_width / 2 - rib_thickness
    rib = (cq.Workplane("YZ")
            .rect(rib_depth, rib_height)
            .extrude(rib_thickness)
            .translate((tx, 0, block_thickness / 2)))
    result = result.union(rib)

mount_positions = [(-block_width/2 + mount_hole_offset, -block_height/2 + mount_hole_offset),
                  ( block_width/2 - mount_hole_offset, -block_height/2 + mount_hole_offset),
                  ( block_width/2 - mount_hole_offset,  block_height/2 - mount_hole_offset),
                  (-block_width/2 + mount_hole_offset,  block_height/2 - mount_hole_offset)]
result = result.faces("<Z").workplane().pushPoints(mount_positions).hole(mount_hole_diameter)

pocket = (cq.Workplane("XZ")
          .rect(pocket_width, pocket_depth)
          .extrude(pocket_height)
          .translate((0, block_height/2 - pocket_depth/2, pocket_height/2)))
result = result.cut(pocket)

inner_pocket = (cq.Workplane("XY")
                .rect(inner_pocket_width, inner_pocket_height)
                .extrude(inner_pocket_depth)
                .translate((0, 0, block_thickness/2 - inner_pocket_depth/2)))
result = result.cut(inner_pocket)

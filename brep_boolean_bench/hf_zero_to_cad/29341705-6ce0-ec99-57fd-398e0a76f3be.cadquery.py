import cadquery as cq

outer_size = 80
outer_thickness = 12
wall_thickness = 2
recess_margin = 10
recess_depth = 6
mount_hole_dia = 4
mount_hole_offset = 12
chamfer_dist = 1
rib_width = 6
rib_height = 8
rib_spacing = 20

base = (cq.Workplane('XY')
        .rect(outer_size, outer_size)
        .extrude(outer_thickness))

hollow = base.shell(-wall_thickness)

top_plate = (cq.Workplane('XY')
            .rect(outer_size - 2*wall_thickness, outer_size - 2*wall_thickness)
            .extrude(wall_thickness)
            .translate((0, 0, outer_thickness - wall_thickness)))

result = hollow.union(top_plate)

pocket_width = outer_size - 2*wall_thickness - 2*recess_margin
result = (result.faces('>Z')
          .workplane()
          .rect(pocket_width, pocket_width)
          .cutBlind(-recess_depth))

hole_positions = [
    ( outer_size/2 - mount_hole_offset,  outer_size/2 - mount_hole_offset),
    (-outer_size/2 + mount_hole_offset,  outer_size/2 - mount_hole_offset),
    ( outer_size/2 - mount_hole_offset, -outer_size/2 + mount_hole_offset),
    (-outer_size/2 + mount_hole_offset, -outer_size/2 + mount_hole_offset)
]
for x, y in hole_positions:
    result = result.faces('>Z').workplane().pushPoints([(x, y)]).hole(mount_hole_dia)

interior_size = outer_size - 2*wall_thickness
rib = (cq.Workplane('XY')
       .rect(rib_width, interior_size)
       .extrude(outer_thickness - wall_thickness))
rib1 = rib.translate((-(interior_size/2 - rib_width/2 - wall_thickness), 0, 0))
rib2 = rib.translate(((interior_size/2 - rib_width/2 - wall_thickness), 0, 0))
result = result.union(rib1).union(rib2)

result = result.faces('>Z').edges().chamfer(chamfer_dist)

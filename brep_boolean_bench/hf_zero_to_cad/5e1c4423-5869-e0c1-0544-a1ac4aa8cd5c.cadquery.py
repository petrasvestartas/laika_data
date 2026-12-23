import cadquery as cq

overall_length = 70
overall_width = 40
thickness = 8
opening_length = 30
opening_width = 20
rib_length = 50
rib_width = 6
rib_height = 6
rib_spacing_y = overall_width / 2
hole_diameter = 8
chamfer_size = 1
pocket_length = 20
pocket_width = 10
pocket_depth = 4
csk_angle = 90
csk_offset = -overall_length/4

base = (cq.Workplane('XY')
        .rect(overall_length, overall_width)
        .extrude(thickness))

base = (base.faces('>Z')
        .workplane()
        .rect(opening_length, opening_width)
        .cutBlind(-thickness))

rib_positions = [-rib_spacing_y, 0, rib_spacing_y]
rib = None
for y_pos in rib_positions:
    rib_piece = (cq.Workplane('XY')
                 .workplane(offset=thickness)
                 .center(0, y_pos)
                 .rect(rib_length, rib_width)
                 .extrude(rib_height))
    rib = rib_piece if rib is None else rib.union(rib_piece)

combined = base.union(rib)

combined = (combined.faces('>Z')
            .workplane()
            .hole(hole_diameter))

combined = (combined.faces('>Z')
            .workplane()
            .center(csk_offset, 0)
            .cskHole(hole_diameter, csk_angle, thickness + rib_height))

combined = (combined.faces('<Z')
            .workplane()
            .moveTo(-overall_length/2 + 5 + pocket_length/2, 0)
            .rect(pocket_length, pocket_width)
            .cutBlind(-pocket_depth))

result = combined.edges('|Z').chamfer(chamfer_size)

import cadquery as cq

total_length = 100.0
total_width = 60.0
total_height = 20.0
channel_width = 20.0
channel_depth = 12.0
pocket_width = 12.0
pocket_depth = 8.0
pocket_height = 6.0
hole_diameter = 5.0
hole_spacing = 40.0
rib_thickness = 2.0
rib_height = 5.0
chamfer_size = 1.0

base = cq.Workplane('XY').box(total_width, total_length, total_height)

channel_cut = (
    base.faces('>Z')
    .workplane()
    .center(0, 0)
    .rect(channel_width, total_length)
    .cutBlind(-channel_depth)
)

channel_chamfer = (
    channel_cut.edges('|Z')
    .chamfer(chamfer_size)
)

pocket = (
    channel_chamfer.faces('>Z')
    .workplane()
    .center(0, 0)
    .rect(pocket_width, pocket_depth)
    .cutBlind(-pocket_height)
)

holes = (
    pocket.faces('>Z')
    .workplane()
    .center(-hole_spacing/2, 0)
    .hole(hole_diameter)
    .center(hole_spacing, 0)
    .hole(hole_diameter)
)

rib = (
    holes.faces('>Y')
    .workplane()
    .rect(rib_thickness, total_width - 2*rib_thickness)
    .extrude(rib_height)
)

result = rib

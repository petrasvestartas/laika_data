import cadquery as cq

channel_length = 80.0
channel_width = 40.0
channel_depth = 20.0
wall_thickness = 2.0
taper_length = 30.0
taper_width_bottom = 28.0
rib_width = 5.0
rib_spacing = 15.0
boss_diameter = 12.0
boss_depth = 5.0
chamfer_size = 0.5

outer = cq.Workplane('XY').box(channel_length, channel_width, channel_depth, centered=(True, False, False))

hollow = outer.faces('<X').shell(-wall_thickness)

inner_taper = (
    cq.Workplane('XY')
    .transformed(offset=(-channel_length/2, 0, 0))
    .rect(taper_width_bottom - 2*wall_thickness, channel_depth - 2*wall_thickness)
    .transformed(offset=(taper_length, 0, 0))
    .rect(channel_width - 2*wall_thickness, channel_depth - 2*wall_thickness)
    .loft()
)
channel = hollow.cut(inner_taper)

usable_length = channel_length - taper_length
num_ribs = int(usable_length // rib_spacing)
rib_positions = [(-channel_length/2 + taper_length + (i+0.5)*rib_spacing, 0) for i in range(num_ribs)]

rib_height = channel_depth - 2*wall_thickness - boss_depth - 2.0
ribs = (
    channel
    .faces('<Z')
    .workplane()
    .pushPoints(rib_positions)
    .rect(rib_width, rib_height)
    .extrude(rib_height)
)

result = (
    ribs
    .faces('<Z')
    .workplane()
    .center(0, 0)
    .circle(boss_diameter/2)
    .cutBlind(boss_depth)
    .edges()
    .chamfer(chamfer_size)
)

import cadquery as cq
BS = cq.selectors.BoxSelector
block_length = 80.0
block_width = 50.0
block_height = 30.0
notch_length = 20.0
chamfer_size = 1.0
mount_hole_diameter = 5.0
mount_hole_offset = 8.0
central_boss_diameter = 12.0
central_boss_extra_height = 5.0
channel_width = 4.0
channel_height = 6.0
channel_pitch = 8.0
port_diameter = 4.0
base = cq.Workplane("XY").box(block_length, block_width, block_height, centered=True)
notch = (
    cq.Workplane("XY")
    .rect(notch_length, block_width)
    .extrude(block_height)
    .translate((block_length/2 - notch_length/2, 0, 0))
)
part = base.cut(notch)
central_boss = (
    cq.Workplane("XY")
    .circle(central_boss_diameter/2)
    .extrude(central_boss_extra_height)
    .translate((0, 0, block_height/2))
)
part = part.union(central_boss)
px = block_length/2 - mount_hole_offset - mount_hole_diameter/2
py = block_width/2 - mount_hole_offset - mount_hole_diameter/2
part = (
    part
    .faces("<Z")
    .workplane()
    .pushPoints([(px, py), (-px, py), (-px, -py), (px, -py)])
    .hole(mount_hole_diameter)
)
channel_turns = block_height / channel_pitch
channel_depth = block_height - 5.0
channel = (
    part
    .faces("<Z")
    .workplane()
    .rect(channel_width, channel_height)
    .twistExtrude(channel_depth, channel_turns*360, combine=False)
)
part = part.cut(channel)
part = (
    part
    .faces("<Z")
    .workplane()
    .center(0, 0)
    .hole(port_diameter)
    .faces(">Z")
    .workplane()
    .center(0, 0)
    .hole(port_diameter)
)
result = (
    part
    .edges(BS((-block_length/2-1, -block_width/2-1, -1), (block_length/2+1, block_width/2+1, block_height+central_boss_extra_height+1)))
    .chamfer(chamfer_size)
)

import cadquery as cq

knob_radius = 30.0
knob_height = 20.0
shaft_radius = 8.0
shaft_depth = 12.0
ring_inner_radius = knob_radius - 3.0
ring_outer_radius = knob_radius + 2.0
ring_height = 4.0
split_gap_width = 3.0
screw_radius = 2.0
screw_depth = 6.0
chamfer_dist = 0.8

# base knob body
base = (
    cq.Workplane('XY')
    .circle(knob_radius)
    .extrude(knob_height)
    .faces('>Z')
    .workplane()
    .tag('knob_top')
)

# shaft bore through knob (centered)
shaft_bore = (
    base
    .workplaneFromTagged('knob_top')
    .circle(shaft_radius)
    .cutBlind(-shaft_depth)
)

# split-ring around knob (intersecting)
ring = (
    cq.Workplane('XY')
    .circle(ring_outer_radius)
    .circle(ring_inner_radius)
    .extrude(ring_height)
)
# cut split gap
split_gap = (
    cq.Workplane('XY')
    .box(ring_outer_radius*2 + 2, split_gap_width, ring_height)
    .translate((0, 0, ring_height/2))
)
ring_split = ring.cut(split_gap)
# position ring on knob (centered radially, placed near mid-height)
ring_assembled = ring_split.translate((0, 0, knob_height/2 - ring_height/2))

# set-screw pocket recessed on side of knob
screw_pocket = (
    cq.Workplane('YZ')
    .circle(screw_radius)
    .extrude(-screw_depth)
    .translate((knob_radius, 0, knob_height/2))
)

# combine all features, ensuring single solid
result = (
    shaft_bore
    .union(ring_assembled)
    .cut(screw_pocket)
    .edges('<<Z')
    .chamfer(chamfer_dist)
)

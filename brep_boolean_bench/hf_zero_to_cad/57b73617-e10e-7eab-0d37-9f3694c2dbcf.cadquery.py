import cadquery as cq

arm_length = 30.0
arm_width = 20.0
rail_thickness = 8.0
keyway_width = 6.0
keyway_depth = 2.5
chamfer_distance = 1.5
hole_diameter = 4.0
hole_offset = 8.0
rib_scale = 0.6

center_half = arm_width / 2.0
arm_offset = center_half + arm_length / 2.0

center_block = cq.Workplane('XY').rect(arm_width, arm_width).extrude(rail_thickness)
vertical_top = (
    cq.Workplane('XY')
    .rect(arm_width, arm_length)
    .translate((0, arm_offset, 0))
    .extrude(rail_thickness)
)
vertical_bottom = (
    cq.Workplane('XY')
    .rect(arm_width, arm_length)
    .translate((0, -arm_offset, 0))
    .extrude(rail_thickness)
)
horizontal_right = (
    cq.Workplane('XY')
    .rect(arm_length, arm_width)
    .translate((arm_offset, 0, 0))
    .extrude(rail_thickness)
)
horizontal_left = (
    cq.Workplane('XY')
    .rect(arm_length, arm_width)
    .translate((-arm_offset, 0, 0))
    .extrude(rail_thickness)
)

base = center_block.union(vertical_top).union(vertical_bottom).union(horizontal_right).union(horizontal_left)

length_key = arm_length - 2 * chamfer_distance

result = (
    base
    .faces('>Z')
    .workplane()
    .center(0, arm_offset)
    .rect(keyway_width, length_key)
    .cutBlind(keyway_depth)
    .center(0, -2 * arm_offset)
    .rect(keyway_width, length_key)
    .cutBlind(keyway_depth)
    .center(arm_offset, 0)
    .rect(length_key, keyway_width)
    .cutBlind(keyway_depth)
    .center(-2 * arm_offset, 0)
    .rect(length_key, keyway_width)
    .cutBlind(keyway_depth)
)

hole_dist = arm_offset - hole_offset

result = (
    result
    .faces('>Z')
    .workplane()
    .center(0, hole_dist)
    .circle(hole_diameter / 2)
    .cutBlind(-rail_thickness)
    .center(0, -2 * hole_dist)
    .circle(hole_diameter / 2)
    .cutBlind(-rail_thickness)
    .center(hole_dist, 0)
    .circle(hole_diameter / 2)
    .cutBlind(-rail_thickness)
    .center(-2 * hole_dist, 0)
    .circle(hole_diameter / 2)
    .cutBlind(-rail_thickness)
)

result = result.edges().chamfer(chamfer_distance)

rib = (
    cq.Workplane('XY')
    .rect(arm_width * rib_scale, arm_width * rib_scale)
    .extrude(rail_thickness * 0.5)
)

result = result.union(rib)

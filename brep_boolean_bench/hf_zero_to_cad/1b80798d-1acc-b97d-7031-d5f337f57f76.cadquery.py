import cadquery as cq
import math
leaf_width = 80.0
leaf_height = 30.0
thickness = 8.0
tab_length = 30.0
tab_base_width = 12.0
pilot_hole_diameter = 5.0
central_pin_diameter = 10.0
mounting_hole_diameter = 6.0
mounting_hole_offset = 10.0
rib_width = 6.0
rib_height = 12.0
rib_spacing = 20.0
chamfer_angle = 20.0
chamfer_dist = thickness * math.tan(math.radians(chamfer_angle))
profile = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (leaf_width, 0),
        (leaf_width, leaf_height),
        (0, leaf_height),
        (0, leaf_height/2 + tab_base_width/2),
        (-tab_length, leaf_height/2),
        (0, leaf_height/2 - tab_base_width/2),
        (0, 0)
    ])
    .close()
    .extrude(thickness)
)
leaf = profile
leaf = (
    leaf
    .faces("<Z")
    .workplane()
    .center(-tab_length/2, leaf_height/2)
    .hole(pilot_hole_diameter, depth=thickness)
)
leaf = (
    leaf
    .faces("+Z")
    .workplane()
    .center(leaf_width/2, leaf_height/2)
    .hole(central_pin_diameter)
)
leaf = (
    leaf
    .faces("+Z")
    .workplane()
    .pushPoints([
        (mounting_hole_offset, mounting_hole_offset),
        (leaf_width - mounting_hole_offset, mounting_hole_offset),
        (mounting_hole_offset, leaf_height - mounting_hole_offset),
        (leaf_width - mounting_hole_offset, leaf_height - mounting_hole_offset)
    ])
    .hole(mounting_hole_diameter)
)
num_ribs = int((leaf_width - 2*mounting_hole_offset) / rib_spacing) + 1
rib_positions = [mounting_hole_offset + i * rib_spacing for i in range(num_ribs)]
leaf = (
    leaf
    .faces("-Z")
    .workplane()
    .pushPoints([(x, leaf_height/2) for x in rib_positions])
    .rect(rib_width, rib_height)
    .cutBlind(thickness/2)
)
leaf = leaf.edges("|Z").chamfer(chamfer_dist)
result = leaf
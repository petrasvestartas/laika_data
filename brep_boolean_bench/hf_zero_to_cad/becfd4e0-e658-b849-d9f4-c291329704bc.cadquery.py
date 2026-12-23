import cadquery as cq

leg_length = 80.0
other_leg = 60.0
thickness = 10.0
extrude_height = 15.0
chamfer_dist = 3.2
hole_diameter = 6.35
rib_height = 5.0
rib_width = 10.0
rib_depth = 5.0
slot_length = 15.0
slot_depth = thickness - 2.0

outer_profile = [
    (0, 0),
    (leg_length, 0),
    (leg_length, thickness),
    (thickness, thickness),
    (thickness, other_leg),
    (0, other_leg),
]

result = cq.Workplane("XY").polyline(outer_profile).close().extrude(extrude_height)

result = result.edges().chamfer(chamfer_dist)

# central through hole at inner corner
result = result.faces("<Z").workplane().center(thickness/2, thickness/2).hole(hole_diameter)

# add reinforcing rib on outer corner of longer leg
rib = (
    cq.Workplane("XY")
    .center(leg_length - rib_width/2, thickness/2)
    .rect(rib_width, rib_depth)
    .extrude(rib_height)
)
result = result.union(rib)

# cut a slot pocket along longer leg near its end
result = (
    result.faces("<Z")
    .workplane()
    .center(leg_length - slot_length/2 - 10, thickness/2)
    .rect(slot_length, slot_depth)
    .cutBlind(-extrude_height)
)

# ensure geometry is valid
assert result.solids().size() == 1

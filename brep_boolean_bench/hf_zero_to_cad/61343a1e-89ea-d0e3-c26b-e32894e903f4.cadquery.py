import cadquery as cq

leaf_length = 80.0
leaf_width = 20.0
leaf_thickness = 5.0
web_width = 6.0
web_length = 30.0
tab_width = 8.0
tab_depth = 4.0
tab_height = 10.0
tab_recess = 1.5
chamfer_dist = 0.5
rib_height = 2.0
rib_thickness = 1.0
rib_spacing = 10.0

half_length = leaf_length / 2.0
half_width = leaf_width / 2.0
half_web_length = web_length / 2.0

points = [
    (-half_length, -half_width),
    (-half_length, half_width),
    (-half_web_length, half_width),
    (-half_web_length, web_width / 2.0),
    (half_web_length, web_width / 2.0),
    (half_web_length, half_width),
    (half_length, half_width),
    (half_length, -half_width),
    (half_web_length, -half_width),
    (half_web_length, -web_width / 2.0),
    (-half_web_length, -web_width / 2.0),
    (-half_web_length, -half_width),
]

leaf_profile = cq.Sketch().polygon(points)

base = (
    cq.Workplane("XY")
    .add(leaf_profile)
    .extrude(leaf_thickness)
)

# left mounting tab pocket
result = (
    base
    .faces(">Z")
    .workplane(offset=-tab_recess)
    .center(-half_length + tab_depth / 2.0, 0)
    .rect(tab_width, tab_height)
    .cutBlind(-tab_recess)
)

# right mounting tab pocket
result = (
    result
    .faces(">Z")
    .workplane(offset=-tab_recess)
    .center(half_length - tab_depth / 2.0, 0)
    .rect(tab_width, tab_height)
    .cutBlind(-tab_recess)
)

# rib cutouts on inner side
rib_count = int((leaf_length - 2 * tab_depth) // rib_spacing)
rib_positions = [ -half_length + tab_depth + rib_spacing * i for i in range(1, rib_count + 1) ]
for x in rib_positions:
    result = (
        result
        .faces("<Z")
        .workplane()
        .center(x, 0)
        .rect(rib_thickness, leaf_width - 2 * tab_recess)
        .cutBlind(-rib_height)
    )

# chamfer outer side edges (all four side faces)
result = result.faces(">X").edges().chamfer(chamfer_dist)
result = result.faces("<X").edges().chamfer(chamfer_dist)
result = result.faces(">Y").edges().chamfer(chamfer_dist)
result = result.faces("<Y").edges().chamfer(chamfer_dist)

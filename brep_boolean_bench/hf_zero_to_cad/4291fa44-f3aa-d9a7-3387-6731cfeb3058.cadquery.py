import cadquery as cq
from types import SimpleNamespace as Measures

# Define primary dimensions (max 100 units scale)
params = Measures(
    body_width=70.0,
    body_height=30.0,
    thickness=5.0,
    knuckle_radius=6.0,
    knuckle_spacing=30.0,
    pin_diameter=2.5,
    split_gap_width=1.0,
    split_gap_depth=1.2,
    stop_width=12.0,
    stop_height=8.0,
    stop_depth=3.0,
    chamfer=0.5,
    fillet=1.0
)

p = params

# Base body plate
base = (
    cq.Workplane("XY")
    .rect(p.body_width, p.body_height)
    .extrude(p.thickness)
)

# Knuckles on either side of the central web
knuckle1 = (
    cq.Workplane("XY")
    .center(-p.knuckle_spacing/2, 0)
    .circle(p.knuckle_radius)
    .extrude(p.thickness)
)
knuckle2 = (
    cq.Workplane("XY")
    .center(p.knuckle_spacing/2, 0)
    .circle(p.knuckle_radius)
    .extrude(p.thickness)
)

# Union body and knuckles
hinge_body = base.union(knuckle1).union(knuckle2)

# Split pin hole through knuckles (pin axis along X)
pin_hole = (
    hinge_body.faces(">Z").workplane(invert=True)
    .center(0, 0)
    .hole(p.pin_diameter)
)

# Create split gap on pin hole (partial cut)
split_gap = (
    hinge_body.faces(">Z").workplane(invert=True)
    .center(0, 0)
    .rect(p.split_gap_width, p.split_gap_depth)
    .cutBlind(-p.thickness)
)

# Molded stop on one side to limit lid rotation
stop = (
    cq.Workplane("XY")
    .center(p.body_width/2 + p.stop_depth/2, 0)
    .rect(p.stop_depth, p.stop_width)
    .extrude(p.stop_height)
)

# Combine stop with hinge
hinge_with_stop = pin_hole.union(stop)

# Apply functional fillets on outer edges of knuckles
result = (
    hinge_with_stop
    .edges(">>Z")
    .fillet(p.fillet)
    .edges("<<Z")
    .chamfer(p.chamfer)
)

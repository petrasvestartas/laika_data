import cadquery as cq

# Parameter definitions
outer_diameter = 80.0
inner_diameter = 30.0
thickness = 12.0
rim_chamfer = 1.5
hole_diameter = 8.0
hole_pattern_radius = 25.0
num_holes = 8
mount_hole_diameter = 5.0
mount_hole_offset = 15.0
rib_height = 2.0
rib_width = 8.0
rib_spacing = 12.0

# Base flange sketch: outer circle with central cutout to form a ring
base = (
    cq.Workplane("XY")
    .sketch()
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2, mode='s')
    .finalize()
)

flange = base.extrude(thickness)
flange = flange.edges().chamfer(rim_chamfer)

flange = (
    flange.faces(">Z")
    .workplane()
    .polarArray(radius=hole_pattern_radius, count=num_holes, startAngle=0, angle=360)
    .hole(hole_diameter)
)

flange = (
    flange.faces("<Z")
    .workplane()
    .pushPoints([
        (mount_hole_offset, 0),
        (-mount_hole_offset, 0),
        (0, mount_hole_offset),
        (0, -mount_hole_offset),
    ])
    .hole(mount_hole_diameter)
)

# Underside rib pockets arranged linearly across X direction
max_ribs = int((outer_diameter - rib_spacing) // rib_spacing)
if max_ribs < 1:
    max_ribs = 1
flange = (
    flange.faces("<Z")
    .workplane(offset=0)
    .rarray(xSpacing=rib_spacing, ySpacing=0, xCount=max_ribs, yCount=1, center=True)
    .rect(rib_width, rib_width)
    .cutBlind(-rib_height)
)

result = flange
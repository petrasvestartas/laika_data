import cadquery as cq

pipe_length = 80.0
pipe_outer_diameter = 30.0
wall_thickness = 3.0
vent_length = 40.0
vent_width = 2.0
vent_depth = wall_thickness + 0.5
rib_width = 6.0
rib_height = 10.0
rib_thickness = 2.0
rib_chamfer = 0.5
hole_diameter = 4.0
hole_spacing = 20.0
hole_offset = 10.0

cylinder = (
    cq.Workplane("XY")
    .circle(pipe_outer_diameter / 2)
    .extrude(pipe_length)
)

hollow_pipe = cylinder.shell(-wall_thickness)

vent_cut = (
    hollow_pipe.faces("+X")
    .workplane()
    .center(0, 0)
    .rect(vent_width, vent_length)
    .cutBlind(-vent_depth)
)

hole_positions = [
    (-hole_spacing/2, -hole_offset),
    (hole_spacing/2, -hole_offset),
    (-hole_spacing/2, hole_offset),
    (hole_spacing/2, hole_offset)
]
with_holes = (
    vent_cut.faces(">Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

rib = (
    with_holes.faces(">Z")
    .workplane()
    .center(0, 0)
    .rect(rib_width, rib_height)
    .extrude(rib_thickness)
)

result = rib.edges().chamfer(rib_chamfer)

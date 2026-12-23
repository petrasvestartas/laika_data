import cadquery as cq
import math

# Parameters
main_pipe_d = 30.0
branch_pipe_d = 20.0
wall_thk = 5.0
tee_length = 80.0
branch_length = 40.0
chamfer_angle = 60.0
bolt_hole_d = 6.0
bolt_hole_clearance = 2.0
rib_thk = 2.0
rib_height = 6.0
rib_len = tee_length * 0.5

# Derived dimensions
chamfer_half_angle = chamfer_angle / 2.0
cone_length = wall_thk / math.tan(math.radians(chamfer_half_angle))

# Outer cylinders (including wall thickness)
main_outer = (
    cq.Workplane("YZ")
    .circle((main_pipe_d / 2.0) + wall_thk)
    .extrude(tee_length)
    .translate((-tee_length / 2.0, 0, 0))
)
branch_outer = (
    cq.Workplane("XZ")
    .circle((branch_pipe_d / 2.0) + wall_thk)
    .extrude(branch_length)
    .translate((0, -branch_length / 2.0, 0))
)
outer_union = main_outer.union(branch_outer)

# Inner cylinders (voids)
main_inner = (
    cq.Workplane("YZ")
    .circle(main_pipe_d / 2.0)
    .extrude(tee_length)
    .translate((-tee_length / 2.0, 0, 0))
)
branch_inner = (
    cq.Workplane("XZ")
    .circle(branch_pipe_d / 2.0)
    .extrude(branch_length)
    .translate((0, -branch_length / 2.0, 0))
)
inner_union = main_inner.union(branch_inner)

# Base tee solid with constant wall thickness
tee_base = outer_union.cut(inner_union)

# Create 60° chamfer on branch inlet using a conical cut
cone_solid = (
    cq.Solid.makeCone(wall_thk, 0, cone_length)
    .rotate((0, 0, 0), (1, 0, 0), -90)
    .translate((0, branch_length / 2.0, 0))
)
tee_chamfered = tee_base.cut(cone_solid)

# Add reinforcing ribs on the top (+Z) of the main pipe
rib_top = (
    tee_chamfered.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rib_len, rib_height)
    .extrude(rib_thk)
)
# Add matching ribs on the bottom (-Z) side
rib_bottom = (
    rib_top.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rib_len, rib_height)
    .extrude(-rib_thk)
)

# Drill bolt clearance holes through the side wall of the main pipe
hole_offset = (main_pipe_d / 2.0) + wall_thk + bolt_hole_clearance
bolt_hole = (
    cq.Workplane("YZ")
    .center(hole_offset, 0)
    .circle(bolt_hole_d / 2.0)
    .extrude(tee_length)
    .translate((-tee_length / 2.0, 0, 0))
)
result = rib_bottom.cut(bolt_hole)

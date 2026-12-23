import cadquery as cq
from types import SimpleNamespace as Measures

# Define dimensional parameters (max dimension 100 units)
params = Measures(
    outer_width=80.0,
    outer_depth=30.0,
    outer_height=12.0,
    wall_thickness=2.0,
    chamfer_size=0.5,
    groove_angle=60.0,  # degrees for reference
    groove_depth=3.0,
    rib_height=2.0,
    hole_1=Measures(position=20.0, diameter=4.0, cbore_diameter=6.0, cbore_depth=4.0),
    hole_2=Measures(position=40.0, diameter=4.0, cbore_diameter=6.0, cbore_depth=4.0),
    hole_3=Measures(position=60.0, diameter=4.0, cbore_diameter=6.0, cbore_depth=4.0)
)
p = params

# Base shell
base = (
    cq.Workplane("XY")
    .box(p.outer_width, p.outer_depth, p.outer_height)
    .shell(-p.wall_thickness)  # negative for interior offset
    .edges("<Z")
    .chamfer(p.chamfer_size)
)

# V‑groove on the +X side face
v_groove = (
    base.faces(">X").workplane()
    .center(0, 0)
    .polyline([
        (0, -p.outer_height/2),
        (p.groove_depth, 0),
        (0, p.outer_height/2),
    ])
    .close()
    .cutBlind(p.groove_depth)
)

# Counter‑bored holes on the top face
holes = (
    v_groove.faces(">Z").workplane()
    .pushPoints([
        (p.hole_1.position - p.outer_width/2, 0),
        (p.hole_2.position - p.outer_width/2, 0),
        (p.hole_3.position - p.outer_width/2, 0),
    ])
    .cboreHole(p.hole_1.diameter, p.hole_1.cbore_diameter, p.hole_1.cbore_depth)
)

# Internal reinforcing rib aligned along width at mid‑height
rib = (
    cq.Workplane("XY")
    .box(p.outer_width - 2*p.wall_thickness, p.wall_thickness, p.rib_height)
    .translate((0, 0, 0))
)

# Assemble final part
result = holes.union(rib)

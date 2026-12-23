import cadquery as cq
from types import SimpleNamespace as Measures

meas = Measures(
    outer_diameter = 70.0,
    height = 12.0,
    wall_thickness = 2.0,
    fillet_radius = 0.7,
    chamfer_distance = 0.3,
    groove = Measures(
        depth = 1.5,
        width = 3.0,
        position = 8.0
    ),
    mount_hole = Measures(
        diameter = 3.0,
        counterbore_diameter = 5.5,
        counterbore_depth = 2.5,
        positions = [20.0, 50.0]
    )
)

m = meas

outer_radius = m.outer_diameter / 2

base = (
    cq.Workplane('XY')
    .circle(outer_radius)
    .extrude(m.height)
    .shell(-m.wall_thickness)
)

with_groove = (
    base
    .faces('>Z')
    .workplane(offset=m.groove.position - m.height)
    .circle(outer_radius - m.groove.depth / 2)
    .cutBlind(-m.groove.depth)
)

with_holes = (
    with_groove
    .faces('>Z')
    .workplane()
    .pushPoints([(x, 0) for x in m.mount_hole.positions])
    .cboreHole(
        m.mount_hole.diameter,
        m.mount_hole.counterbore_diameter,
        m.mount_hole.counterbore_depth
    )
)

result = (
    with_holes
    .faces('>Z').edges().fillet(m.fillet_radius)
    .edges()
    .chamfer(m.chamfer_distance)
)

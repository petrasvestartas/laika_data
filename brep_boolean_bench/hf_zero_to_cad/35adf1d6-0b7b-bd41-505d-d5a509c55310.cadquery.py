import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    spacer_width = 50.0,
    spacer_length = 30.0,
    spacer_thickness = 8.0,
    pocket_width = 30.0,
    pocket_length = 15.0,
    pocket_depth = 3.0,
    rib_height = 6.0,
    rib_thickness = 2.0,
    rib_length = 12.0,
    rib_offset_from_center = 12.0,
    hole_diameter = 6.0,
    hole_spacing = 15.0,
    hole_count = 3,
    edge_chamfer = 0.5
)

base = (
    cq.Workplane("XY")
    .rect(m.spacer_width, m.spacer_length)
    .extrude(m.spacer_thickness)
)

pocketed = (
    base
    .faces(">Z")
    .workplane()
    .rect(m.pocket_width, m.pocket_length)
    .cutBlind(m.pocket_depth)
)

rib = (
    base
    .faces(">Y")
    .workplane()
    .center(m.rib_offset_from_center, 0)
    .rect(m.rib_thickness, m.rib_height)
    .extrude(m.rib_length)
)

combined = pocketed.union(rib)

with_holes = (
    combined
    .faces(">Z")
    .workplane()
    .center(-((m.hole_count-1)*m.hole_spacing)/2, 0)
    .rarray(m.hole_spacing, 0, m.hole_count, 1)
    .hole(m.hole_diameter)
)

result = (
    with_holes
    .faces(">Z")
    .edges()
    .chamfer(m.edge_chamfer)
)

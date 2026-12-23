import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    width = 80.0,
    height = 50.0,
    thickness = 8.0,
    wall = 4.0,
    slot = Measures(
        width = 12.0,
        height = 30.0
    ),
    rib = Measures(
        width = 6.0,
        height = 20.0
    ),
    fillet = Measures(
        outer = 1.0,
        inner = 0.5
    )
)

outer = cq.Workplane('XY').rect(m.width, m.height).extrude(m.thickness)
inner_cut = (
    cq.Workplane('XY')
    .center(m.wall/2, 0)
    .rect(m.width - m.wall, m.height - 2*m.wall)
    .extrude(m.thickness)
)
profile = outer.cut(inner_cut)
profile = profile.edges('>Z').fillet(m.fillet.outer)
slot_cut = (
    profile.faces('>X').workplane()
    .center(0, 0)
    .rect(m.slot.width, m.slot.height)
    .cutBlind(-m.thickness)
)
rib = (
    cq.Workplane('XY')
    .center(-m.width/2 + m.wall + m.rib.width/2, 0)
    .rect(m.rib.width, m.rib.height)
    .extrude(m.thickness)
)
result = slot_cut.union(rib)

import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    outer_radius=45.0,
    inner_radius=30.0,
    block_height=20.0,
    inner_fillet=2.0,
    hole_diameter=4.0,
    hole_count=6,
    hole_center_radius=37.5,
)

profile = (
    cq.Workplane('XZ')
    .moveTo(m.inner_radius, 0)
    .lineTo(m.inner_radius, m.block_height)
    .lineTo(m.outer_radius, m.block_height)
    .lineTo(m.outer_radius, 0)
    .close()
)

solid = profile.revolve(360)

solid = solid.edges('>Z').fillet(m.inner_fillet)

result = (
    solid
    .faces('>Z')
    .workplane()
    .polarArray(radius=m.hole_center_radius, count=m.hole_count, startAngle=0, angle=360)
    .hole(m.hole_diameter)
)

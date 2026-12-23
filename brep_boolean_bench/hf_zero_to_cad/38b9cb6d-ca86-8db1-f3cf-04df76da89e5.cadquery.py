import cadquery as cq
from types import SimpleNamespace as Measures

m = Measures(
    strap_length=80.0,
    strap_height=12.0,
    strap_thickness=8.0,
    wall_thickness=2.0,
    snap_width=10.0,
    snap_height=6.0,
    snap_offset=0.0,
    hole_spacing=40.0,
    hole_offset=4.0,
    hole_diameter=6.0,
    cbore_diameter=10.0,
    cbore_depth=4.0,
    chamfer=0.5,
    protrusion_thickness=2.0,
)

base = (
    cq.Workplane("XY")
    .box(m.strap_length, m.strap_height, m.strap_thickness)
    .translate((0, 0, 0.5 * m.strap_thickness))
)

base = base.edges("|Z").chamfer(m.chamfer)

cavity_depth = m.strap_thickness - 2 * m.wall_thickness
inner_rect_w = m.strap_length - 2 * m.wall_thickness
inner_rect_h = m.strap_height - 2 * m.wall_thickness
base = (
    base
    .faces(">Z")
    .workplane()
    .rect(inner_rect_w, inner_rect_h)
    .cutBlind(-cavity_depth)
)

base = (
    base
    .faces(">Z")
    .workplane()
    .pushPoints([
        (-m.hole_spacing/2, m.hole_offset),
        ( m.hole_spacing/2, m.hole_offset)
    ])
    .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
)

inner_wall_x = -0.5 * m.strap_length + m.wall_thickness
protrusion_center_x = inner_wall_x + 0.5 * m.protrusion_thickness
protrusion = (
    cq.Workplane("XY")
    .center(protrusion_center_x, 0)
    .box(m.snap_width, m.snap_height, m.protrusion_thickness)
)

result = base.union(protrusion)

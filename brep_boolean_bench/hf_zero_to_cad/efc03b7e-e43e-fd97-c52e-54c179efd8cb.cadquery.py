import cadquery as cq
from types import SimpleNamespace as Measures

measures = Measures(
    bar_length=80.0,
    bar_height=12.0,
    bar_thickness=6.0,
    end_radius=6.0,
    cutout_width=20.0,
    cutout_height=8.0,
    hole1_offset=25.0,
    hole2_offset=-25.0,
    hole_diameter=4.0,
    cbore_diameter=7.0,
    cbore_depth=3.5,
    chamfer_distance=0.3
)

m = measures
mid_section_length = m.bar_length - 2 * m.end_radius
middle = cq.Workplane("XY").box(mid_section_length, m.bar_height, m.bar_thickness)
left_end = (
    cq.Workplane("XY")
    .cylinder(m.bar_thickness, m.end_radius)
    .translate((-mid_section_length / 2 + m.end_radius / 2, 0, 0))
)
right_end = (
    cq.Workplane("XY")
    .cylinder(m.bar_thickness, m.end_radius)
    .translate((mid_section_length / 2 - m.end_radius / 2, 0, 0))
)
base_bar = middle.union(left_end).union(right_end)
with_cutout = (
    base_bar
    .faces(">Z")
    .workplane()
    .rect(m.cutout_width, m.cutout_height)
    .cutBlind(-m.bar_thickness)
)
with_holes = (
    with_cutout
    .faces(">Z")
    .workplane()
    .pushPoints([(m.hole1_offset, 0), (m.hole2_offset, 0)])
    .cboreHole(m.hole_diameter, m.cbore_diameter, m.cbore_depth)
)
result = (
    with_holes
    .edges()
    .chamfer(m.chamfer_distance)
)

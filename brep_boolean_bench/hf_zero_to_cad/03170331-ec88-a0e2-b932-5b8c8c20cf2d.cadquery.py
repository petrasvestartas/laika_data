import cadquery as cq
from types import SimpleNamespace as Measures

measures = Measures(
    strap_length = 80.0,
    strap_width = 30.0,
    strap_thickness = 5.0,
    top_radius = 4.0,
    notch_offset = 10.0,
    notch_width = 6.0,
    notch_height = 12.0,
    hole_dia = 3.0,
    hole_spacing = 12.0,
    num_holes = 5,
    chamfer_dist = 0.5,
    countersink_dia = 5.0,
    countersink_depth = 2.0,
    cbore_dia = 4.5,
    cbore_depth = 2.5
)
m = measures

# base strap with rounded top corners
base = (
    cq.Workplane("XY")
    .sketch()
    .rect(m.strap_length, m.strap_width)
    .vertices().fillet(m.top_radius)
    .finalize()
    .extrude(m.strap_thickness)
)

# side notch cut through thickness
notch = (
    base.faces(">Z").workplane()
    .center(-m.strap_length/2 + m.notch_offset, 0)
    .rect(m.notch_width, m.notch_height)
    .cutBlind(-m.strap_thickness)
)

# array of perforations along length, through thickness
perforated = (
    notch.faces(">Z").workplane()
    .rarray(m.hole_spacing, 0, m.num_holes, 1)
    .hole(m.hole_dia)
)

# countersunk holes for strap attachment
countersunk = (
    perforated.faces(">Z").workplane()
    .rarray(m.hole_spacing, 0, m.num_holes, 1)
    .cskHole(m.hole_dia, m.countersink_dia, m.countersink_depth)
)

# cbore holes for more robust fastening
final = (
    countersunk.faces(">Z").workplane()
    .rarray(m.hole_spacing, 0, m.num_holes, 1)
    .cboreHole(m.hole_dia, m.cbore_dia, m.cbore_depth)
)

# small chamfer on top edges for safety
result = (
    final.edges(">Z").chamfer(m.chamfer_dist)
)

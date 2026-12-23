import cadquery as cq

flange_length = 80.0
flange_width = 50.0
flange_thickness = 8.0
tab_length = 30.0
tab_width = 20.0
chamfer_size = 1.0
hole_diameter = 5.0
cbore_diameter = 9.0
cbore_depth = 3.0
hole_spacing_x = 20.0
hole_spacing_y = 20.0
hole_rows = 2
hole_cols = 2

base = (
    cq.Workplane("XY")
    .sketch()
    .rect(flange_length, flange_width)
    .finalize()
    .extrude(flange_thickness)
)

tab = (
    cq.Workplane("XY")
    .center(flange_length / 2 - tab_length / 2, 0)
    .sketch()
    .rect(tab_length, tab_width)
    .finalize()
    .extrude(flange_thickness)
)

result = base.union(tab)

result = result.edges("|Z").chamfer(chamfer_size)

result = (
    result.faces(">Z")
    .workplane()
    .rarray(hole_spacing_x, hole_spacing_y, hole_cols, hole_rows)
    .cboreHole(
        hole_diameter,
        cbore_diameter,
        cbore_depth,
        depth=flange_thickness,
    )
)

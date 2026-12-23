import cadquery as cq

arm_length = 80.0
arm_width = 30.0
arm_thickness = 8.0
rib_width = 6.0
rib_height = 12.0
flange_length = 20.0
flange_width = 40.0
chamfer_dist = 2.0
hole_dia = 4.0
hole_spacing = 12.0
hole_rows = 2
hole_cols = 3
edge_margin = 8.0

base = (
    cq.Workplane("YZ")
    .rect(arm_width, arm_thickness)
    .extrude(arm_length)
)

rib = (
    cq.Workplane("YZ")
    .transformed(offset=cq.Vector(0, 0, arm_thickness))
    .rect(rib_width, rib_height)
    .extrude(arm_length)
)

flange = (
    cq.Workplane("YZ")
    .rect(flange_width, arm_thickness)
    .extrude(-flange_length)
)

assembled = base.union(rib).union(flange)

hole_pattern = (
    assembled.faces(">Z")
    .workplane()
    .rarray(
        hole_spacing,
        (arm_width - 2 * edge_margin) / (hole_rows - 1),
        hole_cols,
        hole_rows,
        center=True,
    )
    .hole(hole_dia)
)

result = (
    hole_pattern
    .faces("<X")
    .edges()
    .chamfer(chamfer_dist)
)

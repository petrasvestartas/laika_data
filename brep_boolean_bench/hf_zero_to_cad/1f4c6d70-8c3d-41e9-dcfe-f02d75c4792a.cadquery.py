import cadquery as cq

bracket_width = 60.0
bracket_height = 40.0
bracket_thickness = 6.0
hinge_clearance_diameter = 10.0
plate_margin = 5.0
plate_recess_depth = 2.0
hole_diameter = 4.0
hole_spacing_x = 15.0
hole_spacing_y = 12.0
hole_cols = 3
hole_rows = 2
fillet_radius = 0.2
rib_thickness = 2.0
rib_height = 10.0
rib_spacing = 12.0

base = (
    cq.Workplane("XY")
    .rect(bracket_width, bracket_height)
    .extrude(bracket_thickness)
)

cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .cylinder(bracket_thickness, hinge_clearance_diameter / 2.0)
)

result = base.cut(cylinder)

result = (
    result.faces("<Z")
    .workplane()
    .rect(bracket_width - 2 * plate_margin, bracket_height - 2 * plate_margin)
    .cutBlind(plate_recess_depth)
)

rib = (
    result.faces(">Z")
    .workplane()
    .center(-bracket_width/2 + rib_spacing, 0)
    .rect(rib_thickness, bracket_height)
    .extrude(rib_height)
)
result = result.union(rib)

result = (
    result.faces(">Z")
    .workplane()
    .rarray(hole_spacing_x, hole_spacing_y, hole_cols, hole_rows, center=True)
    .hole(hole_diameter)
)

result = result.edges("|Z").fillet(fillet_radius)

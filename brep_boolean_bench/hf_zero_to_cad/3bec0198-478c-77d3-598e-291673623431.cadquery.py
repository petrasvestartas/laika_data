import cadquery as cq

base_length = 80.0
base_width = 30.0
base_thickness = 6.0
base_notch_width = 12.0
base_notch_depth = 8.0
vertical_height = 70.0
vertical_thickness = base_thickness
hole_diameter = 5.0
hole_clearance = 0.5
hole_cbore_dia = 8.0
hole_cbore_depth = 2.0

l_outline = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_width)
    .lineTo(vertical_thickness, base_width)
    .lineTo(vertical_thickness, base_width + vertical_height)
    .lineTo(0, base_width + vertical_height)
    .close()
)
bracket_body = l_outline.extrude(base_thickness)

notch = (
    cq.Workplane("XY")
    .center(base_length - base_notch_width/2, base_notch_depth/2)
    .rect(base_notch_width, base_notch_depth)
    .extrude(base_thickness)
)
bracket_body = bracket_body.cut(notch)

hole_spacing_x = (vertical_thickness - 2 * hole_clearance) / (5 - 1)
hole_spacing_y = (vertical_height - 2 * hole_clearance) / (2 - 1)
bracket_body = (
    bracket_body.faces(">Z").workplane()
    .center(base_length + vertical_thickness/2, base_width + vertical_height/2)
    .rarray(hole_spacing_x, hole_spacing_y, 5, 2)
    .cboreHole(hole_diameter, hole_cbore_dia, hole_cbore_depth)
)

result = bracket_body
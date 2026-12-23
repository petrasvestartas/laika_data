import cadquery as cq

# Parameters
body_width = 80.0
body_height = 40.0
body_thickness = 10.0
clamp_gap = 12.0
jaw_cut_width = clamp_gap
jaw_cut_height = body_height - 6.0
jaw_cut_depth = body_thickness - 2.0  # leave 2 mm web at bottom
stiffener_thickness = 6.0
stiffener_height = 30.0
hole_diameter = 6.0
chamfer_dist = 2.0
countersink_diameter = 10.0
countersink_depth = 2.0
slot_width = 3.0
slot_length = 15.0
slot_spacing = 12.0

# Base plate
result = (
    cq.Workplane("XY")
    .rect(body_width, body_height)
    .extrude(body_thickness)
)
# Cut gap on left side, leaving a thin web at bottom
result = (
    result.faces(">Z")
    .workplane(invert=True)
    .center(-body_width / 2 + jaw_cut_width / 2, 0)
    .rect(jaw_cut_width, jaw_cut_height)
    .cutBlind(-jaw_cut_depth)
)
# Add stiffener on right side and fuse
result = (
    result.faces(">Z")
    .workplane(invert=True)
    .center(body_width / 2 - stiffener_thickness / 2, 0)
    .rect(stiffener_thickness, stiffener_height)
    .extrude(body_thickness, combine=True)
)
# Through hole at center of mounting face
result = (
    result.faces(">Z")
    .workplane()
    .hole(hole_diameter)
)
# Chamfer outer perimeter of mounting face
result = (
    result.faces(">Z")
    .edges()
    .chamfer(chamfer_dist)
)
# Countersunk fastener holes on stiffener top surface
result = (
    result.faces(">X")
    .workplane()
    .center(0, stiffener_height / 4)
    .cskHole(countersink_diameter, hole_diameter, countersink_depth)
    .center(0, -stiffener_height / 2)
    .cskHole(countersink_diameter, hole_diameter, countersink_depth)
)
# Ventilation slots on left side face
result = (
    result.faces("<X")
    .workplane()
    .rarray(slot_spacing, 0, int((body_height - 2 * slot_spacing) / slot_spacing), 1)
    .rect(slot_width, slot_length)
    .cutBlind(-body_thickness + 2.0)
)

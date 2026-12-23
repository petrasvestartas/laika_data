import cadquery as cq

# Parameters
outer_width = 80.0
outer_length = 60.0
flange_thickness = 8.0
cutout_width = 40.0
cutout_length = 30.0
hole_diameter = 5.0
hole_spacing = 20.0
countersink_diameter = 8.5
countersink_depth = 2.0
chamfer_size = 1.0
rib_thickness = 2.0
rib_height = 4.0
rib_offset = 5.0

# Base flange with rectangular cutout
base = (
    cq.Workplane('XY')
    .rect(outer_width, outer_length)
    .extrude(flange_thickness)
    .faces('>Z')
    .workplane()
    .rect(cutout_width, cutout_length)
    .cutBlind(-flange_thickness)
)

# Add reinforcing ribs around cutout perimeter (four ribs)
rib_profile = (
    cq.Workplane('XY')
    .rect(cutout_width + 2 * rib_offset, rib_thickness)
    .extrude(rib_height)
)

rib1 = rib_profile.translate((0, -(cutout_length/2 + rib_offset), flange_thickness))
rib2 = rib_profile.translate((0, cutout_length/2 + rib_offset, flange_thickness))

rib_profile_vert = (
    cq.Workplane('XY')
    .rect(rib_thickness, cutout_length + 2 * rib_offset)
    .extrude(rib_height)
)

rib3 = rib_profile_vert.translate((-(cutout_width/2 + rib_offset), 0, flange_thickness))
rib4 = rib_profile_vert.translate(((cutout_width/2 + rib_offset), 0, flange_thickness))

flanged_with_ribs = base.union(rib1).union(rib2).union(rib3).union(rib4)

# Add countersunk self‑tapping holes in a square pattern centered in cutout
hole_pattern = (
    flanged_with_ribs
    .faces('>Z')
    .workplane()
    .center(-hole_spacing/2, -hole_spacing/2)
    .cboreHole(hole_diameter, countersink_diameter, countersink_depth)
    .center(hole_spacing, 0)
    .cboreHole(hole_diameter, countersink_diameter, countersink_depth)
    .center(0, hole_spacing)
    .cboreHole(hole_diameter, countersink_diameter, countersink_depth)
    .center(-hole_spacing, 0)
    .cboreHole(hole_diameter, countersink_diameter, countersink_depth)
)

# Apply chamfer to outer edges for safety
result = (
    hole_pattern
    .edges("<<Z")
    .chamfer(chamfer_size)
)

import cadquery as cq
plate_width = 80.0
plate_height = 50.0
plate_thickness = 5.0
corner_fillet_radius = 5.0
vent_oval_width = 8.0
vent_oval_height = 12.0
vent_spacing_x = 12.0
vent_spacing_y = 18.0
vent_cols = 5
vent_rows = 2
mounting_hole_diameter = 4.0
mounting_hole_offset = corner_fillet_radius + 3.0
rib_width = 6.0
rib_thickness = 2.0
# Base plate with rounded corners
result = (
    cq.Workplane("XY")
    .sketch()
    .rect(plate_width, plate_height)
    .vertices()
    .fillet(corner_fillet_radius)
    .finalize()
    .extrude(plate_thickness)
)
# Mounting holes at four corners offset from edges
hole_pts = [
    (-plate_width/2 + mounting_hole_offset, -plate_height/2 + mounting_hole_offset),
    ( plate_width/2 - mounting_hole_offset, -plate_height/2 + mounting_hole_offset),
    (-plate_width/2 + mounting_hole_offset,  plate_height/2 - mounting_hole_offset),
    ( plate_width/2 - mounting_hole_offset,  plate_height/2 - mounting_hole_offset),
]
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints(hole_pts)
    .hole(mounting_hole_diameter)
)
# Vent matrix of oval cutouts
result = (
    result.faces(">Z")
    .workplane()
    .rarray(vent_spacing_x, vent_spacing_y, vent_cols, vent_rows)
    .ellipse(vent_oval_width/2, vent_oval_height/2)
    .cutBlind(-plate_thickness)
)
# Reinforcing rib on back side along bottom edge
result = (
    result.faces("<Z")
    .workplane()
    .center(0, -plate_height/2 + rib_width/2)
    .rect(plate_width, rib_width)
    .extrude(rib_thickness)
)
